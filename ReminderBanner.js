export default function ReminderBanner({ message }) {
  if (!message) return null;

  return (
    <div
      style={{
        background: "#fff3cd",
        color: "#664d03",
        padding: "10px",
        borderRadius: "6px",
        marginBottom: "12px",
        fontSize: "14px"
      }}
    >
      {message}
    </div>
  );
}
