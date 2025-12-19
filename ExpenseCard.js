export default function ExpenseCard({ title, amount, status }) {
  return (
    <div
      style={{
        border: "1px solid #ddd",
        padding: "12px",
        marginBottom: "10px",
        borderRadius: "8px",
        background: "#fff"
      }}
    >
      <h4 style={{ margin: "0 0 6px 0" }}>{title}</h4>

      <p style={{ margin: "4px 0", color: "#555" }}>
        Amount: ₹{amount}
      </p>

      <p style={{ margin: "4px 0", fontSize: "14px", color: "#777" }}>
        {status === "due"
          ? "Pending — settle when comfortable 🙂"
          : "Settled peacefully ✅"}
      </p>
    </div>
  );
}
