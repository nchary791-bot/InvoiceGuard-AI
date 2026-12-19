
import { useEffect, useState } from "react";
import axios from "axios";
import {
  LayoutDashboard,
  FileText,
  Upload,
  CheckCircle,
  Clock,
  AlertTriangle,
  Search,
  RefreshCw,
  Eye,
  Sparkles,
  Check,
  X,
} from "lucide-react";
import "./App.css";

const API_URL = "http://127.0.0.1:8000/api/invoices/";

function App() {
  const [invoices, setInvoices] = useState([]);
  const [loading, setLoading] = useState(true);
  const [uploading, setUploading] = useState(false);
  const [search, setSearch] = useState("");
  const [selectedInvoice, setSelectedInvoice] = useState(null);
  const [message, setMessage] = useState("");
  const [processingId, setProcessingId] = useState(null);

  const fetchInvoices = async () => {
    try {
      const response = await axios.get(API_URL);
      setInvoices(response.data);

      // Keep the selected invoice updated after review.
      if (selectedInvoice) {
        const updated = response.data.find(
          (item) => item.id === selectedInvoice.id
        );
        if (updated) setSelectedInvoice(updated);
      }
    } catch (error) {
      setMessage("Could not connect to the backend. Check Django server.");
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchInvoices();
  }, []);

  const uploadInvoice = async (event) => {
    const file = event.target.files[0];
    if (!file) return;

    const formData = new FormData();
    formData.append("file", file);

    setUploading(true);
    setMessage("");

    try {
      await axios.post(API_URL, formData);
      setMessage("Invoice uploaded successfully!");
      await fetchInvoices();
    } catch (error) {
      setMessage(
        error.response?.data?.file?.[0] ||
        "Invoice upload failed. Please try again."
      );
    } finally {
      setUploading(false);
      event.target.value = "";
    }
  };

  const extractInvoice = async (id) => {
    setProcessingId(id);
    setMessage("AI is extracting invoice details...");

    try {
      await axios.post(`${API_URL}${id}/extract/`);
      setMessage("AI extraction completed successfully!");
      await fetchInvoices();
    } catch (error) {
      setMessage(
        error.response?.data?.error ||
        "AI extraction failed. Please try again."
      );
    } finally {
      setProcessingId(null);
    }
  };

  const reviewInvoice = async (id, action) => {
    const actionText = action === "approve" ? "approve" : "reject";

    const confirmed = window.confirm(
      `Are you sure you want to ${actionText} this invoice?`
    );

    if (!confirmed) return;

    setProcessingId(id);
    setMessage(`Processing invoice ${actionText}...`);

    try {
      await axios.post(`${API_URL}${id}/review/`, { action });

      setMessage(`Invoice ${actionText}d successfully!`);
      setSelectedInvoice(null);

      await fetchInvoices();
    } catch (error) {
      setMessage(
        error.response?.data?.error ||
        `Could not ${actionText} invoice. Please try again.`
      );
    } finally {
      setProcessingId(null);
    }
  };

  const filteredInvoices = invoices.filter((invoice) =>
    `${invoice.vendor_name || ""} ${invoice.invoice_number || ""}`
      .toLowerCase()
      .includes(search.toLowerCase())
  );

  const total = invoices.length;

  const pending = invoices.filter(
    (invoice) => ["processing", "needs_review"].includes(invoice.status)
  ).length;

  const ready = invoices.filter(
    (invoice) => invoice.status === "ready_for_review"
  ).length;

  const approved = invoices.filter(
    (invoice) => invoice.status === "approved"
  ).length;

  const rejected = invoices.filter(
    (invoice) => invoice.status === "rejected"
  ).length;

  const formatAmount = (amount) =>
    amount == null
      ? "—"
      : new Intl.NumberFormat("en-IN", {
          style: "currency",
          currency: "INR",
          maximumFractionDigits: 2,
        }).format(amount);

  const formatDate = (value) =>
    value ? new Date(value).toLocaleDateString("en-IN") : "—";

  const formatDateTime = (value) =>
    value ? new Date(value).toLocaleString("en-IN") : "—";

  return (
    <div className="app-layout">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-icon">
            <FileText size={23} />
          </div>
          <div>
            <h2>InvoiceGuard</h2>
            <span>AI WORKSPACE</span>
          </div>
        </div>

        <div className="nav-label">WORKSPACE</div>

        <div className="nav-item active">
          <LayoutDashboard size={19} /> Dashboard
        </div>

        <div className="nav-item">
          <FileText size={19} /> All Invoices
        </div>

        <div className="sidebar-bottom">
          <div className="ai-card">
            <Sparkles size={20} />
            <strong>Powered by Gemini AI</strong>
            <p>Automated invoice extraction and validation.</p>
          </div>

          <div className="user-profile">
            <div className="avatar">IC</div>
            <div>
              <strong>Invoice Admin</strong>
              <span>Workspace</span>
            </div>
          </div>
        </div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <div>
            <span className="breadcrumb">Workspace /</span>
            <strong> Dashboard</strong>
          </div>

          <div className="topbar-right">
            <span className="system-status">
              <span /> System operational
            </span>
          </div>
        </header>

        <section className="page-content">
          <div className="page-heading">
            <div>
              <span className="eyebrow">OVERVIEW</span>
              <h1>Invoice Dashboard</h1>
              <p>
                Monitor, extract and verify your invoices in one place.
              </p>
            </div>

            <label className="upload-button">
              <Upload size={18} />
              {uploading ? "Uploading..." : "Upload Invoice"}

              <input
                type="file"
                accept=".pdf,.jpg,.jpeg,.png"
                onChange={uploadInvoice}
                disabled={uploading}
                hidden
              />
            </label>
          </div>

          {message && (
            <div className="message">{message}</div>
          )}

          <div className="stats-grid">
            <StatCard
              title="Total Invoices"
              value={total}
              icon={<FileText />}
            />

            <StatCard
              title="Pending Review"
              value={pending}
              icon={<Clock />}
            />

            <StatCard
              title="Ready for Review"
              value={ready}
              icon={<AlertTriangle />}
            />

            <StatCard
              title="Approved"
              value={approved}
              icon={<CheckCircle />}
            />
          </div>

          <section className="table-card">
            <div className="table-heading">
              <div>
                <h2>Recent Invoices</h2>
                <p>Uploaded documents and extraction status</p>
              </div>

              <button
                className="refresh-button"
                onClick={fetchInvoices}
              >
                <RefreshCw size={16} /> Refresh
              </button>
            </div>

            <div className="table-toolbar">
              <div className="search-box">
                <Search size={17} />

                <input
                  placeholder="Search vendor or invoice number..."
                  value={search}
                  onChange={(e) => setSearch(e.target.value)}
                />
              </div>

              <span>{filteredInvoices.length} invoices</span>
            </div>

            {loading ? (
              <div className="empty-state">Loading invoices...</div>
            ) : (
              <div className="table-scroll">
                <table>
                  <thead>
                    <tr>
                      <th>INVOICE</th>
                      <th>VENDOR</th>
                      <th>DATE</th>
                      <th>AMOUNT</th>
                      <th>STATUS</th>
                      <th>ACTION</th>
                    </tr>
                  </thead>

                  <tbody>
                    {filteredInvoices.map((invoice) => (
                      <tr key={invoice.id}>
                        <td>
                          <strong>
                            {invoice.invoice_number || `INV-${invoice.id}`}
                          </strong>
                          <span className="sub-text">
                            ID #{invoice.id}
                          </span>
                        </td>

                        <td>
                          {invoice.vendor_name || "Not extracted"}
                        </td>

                        <td>{formatDate(invoice.invoice_date)}</td>

                        <td>{formatAmount(invoice.total_amount)}</td>

                        <td>
                          <StatusBadge status={invoice.status} />
                        </td>

                        <td>
                          <button
                            className="action-button"
                            onClick={() => setSelectedInvoice(invoice)}
                            title="View invoice"
                          >
                            <Eye size={17} />
                          </button>

                          {invoice.status === "processing" && (
                            <button
                              className="extract-button"
                              disabled={processingId === invoice.id}
                              onClick={() => extractInvoice(invoice.id)}
                            >
                              {processingId === invoice.id
                                ? "Extracting..."
                                : "Extract"}
                            </button>
                          )}

                          {invoice.status === "ready_for_review" && (
                            <>
                              <button
                                className="extract-button"
                                disabled={processingId === invoice.id}
                                onClick={() =>
                                  reviewInvoice(invoice.id, "approve")
                                }
                              >
                                <Check size={14} /> Approve
                              </button>

                              <button
                                className="reject-button"
                                disabled={processingId === invoice.id}
                                onClick={() =>
                                  reviewInvoice(invoice.id, "reject")
                                }
                              >
                                <X size={14} /> Reject
                              </button>
                            </>
                          )}

                          {invoice.status === "needs_review" && (
                            <button
                              className="reject-button"
                              disabled={processingId === invoice.id}
                              onClick={() =>
                                reviewInvoice(invoice.id, "reject")
                              }
                            >
                              <X size={14} /> Reject
                            </button>
                          )}
                        </td>
                      </tr>
                    ))}
                  </tbody>
                </table>

                {filteredInvoices.length === 0 && (
                  <div className="empty-state">
                    No invoices found.
                  </div>
                )}
              </div>
            )}
          </section>

          {selectedInvoice && (
            <div
              className="modal-backdrop"
              onClick={() => setSelectedInvoice(null)}
            >
              <div
                className="modal"
                onClick={(e) => e.stopPropagation()}
              >
                <div className="modal-heading">
                  <h2>Invoice Details</h2>

                  <button
                    onClick={() => setSelectedInvoice(null)}
                  >
                    ×
                  </button>
                </div>

                <p>
                  <strong>Vendor:</strong>{" "}
                  {selectedInvoice.vendor_name || "Not extracted"}
                </p>

                <p>
                  <strong>Invoice number:</strong>{" "}
                  {selectedInvoice.invoice_number || "—"}
                </p>

                <p>
                  <strong>Invoice date:</strong>{" "}
                  {formatDate(selectedInvoice.invoice_date)}
                </p>

                <p>
                  <strong>Subtotal:</strong>{" "}
                  {formatAmount(selectedInvoice.subtotal)}
                </p>

                <p>
                  <strong>Tax:</strong>{" "}
                  {formatAmount(selectedInvoice.tax_amount)}
                </p>

                <p>
                  <strong>Total:</strong>{" "}
                  {formatAmount(selectedInvoice.total_amount)}
                </p>

                <p>
                  <strong>Status:</strong>{" "}
                  <StatusBadge status={selectedInvoice.status} />
                </p>

                <p>
                  <strong>Reviewed at:</strong>{" "}
                  {formatDateTime(selectedInvoice.reviewed_at)}
                </p>

                <h3>Validation Issues</h3>

                {selectedInvoice.validation_issues?.length ? (
                  selectedInvoice.validation_issues.map((issue, index) => (
                    <p key={index} className="issue">
                      {typeof issue === "string"
                        ? issue
                        : JSON.stringify(issue)}
                    </p>
                  ))
                ) : (
                  <p>No validation issues recorded.</p>
                )}

                {selectedInvoice.status === "ready_for_review" && (
                  <div className="review-actions">
                    <button
                      className="approve-button"
                      disabled={processingId === selectedInvoice.id}
                      onClick={() =>
                        reviewInvoice(selectedInvoice.id, "approve")
                      }
                    >
                      <Check size={16} /> Approve Invoice
                    </button>

                    <button
                      className="reject-button"
                      disabled={processingId === selectedInvoice.id}
                      onClick={() =>
                        reviewInvoice(selectedInvoice.id, "reject")
                      }
                    >
                      <X size={16} /> Reject Invoice
                    </button>
                  </div>
                )}

                {selectedInvoice.status === "needs_review" && (
                  <div className="review-actions">
                    <button
                      className="reject-button"
                      disabled={processingId === selectedInvoice.id}
                      onClick={() =>
                        reviewInvoice(selectedInvoice.id, "reject")
                      }
                    >
                      <X size={16} /> Reject Invoice
                    </button>
                  </div>
                )}

                <button
                  className="close-button"
                  onClick={() => setSelectedInvoice(null)}
                >
                  Close
                </button>
              </div>
            </div>
          )}
        </section>
      </main>
    </div>
  );
}

function StatCard({ title, value, icon }) {
  return (
    <div className="stat-card">
      <div className="stat-icon">{icon}</div>
      <p>{title}</p>
      <h2>{value}</h2>
    </div>
  );
}

function StatusBadge({ status }) {
  const styles = {
    processing: "yellow",
    needs_review: "orange",
    ready_for_review: "blue",
    approved: "green",
    rejected: "red",
  };

  return (
    <span className={`status-badge ${styles[status] || "gray"}`}>
      {status?.replaceAll("_", " ")}
    </span>
  );
}

export default App;
