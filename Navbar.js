import { Link } from "react-router-dom";

export default function Navbar() {
  return (
    <nav style={{ padding: 10, background: "#f5f5f5" }}>
      <Link to="/dashboard">Dashboard</Link>{" | "}
      <Link to="/create">Add Expense</Link>{" | "}
      <Link to="/payments">Payments</Link>
    </nav>
  );
}
