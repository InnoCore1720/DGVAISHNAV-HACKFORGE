import { useState } from "react";

export default function CreateExpense() {
  const [type, setType] = useState("equal");

  return (
    <div>
      <h3>Create Expense</h3>
      <select onChange={e => setType(e.target.value)}>
        <option value="equal">Equal Split</option>
        <option value="food">Food Bill</option>
      </select>

      {type === "food" && <button onClick={() => window.location="/food"}>Upload Food Bill</button>}
    </div>
  );
}
