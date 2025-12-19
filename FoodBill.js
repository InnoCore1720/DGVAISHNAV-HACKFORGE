import { useState } from "react";

export default function FoodBill() {
  const [items, setItems] = useState([
    { name: "Biryani", price: 120, selected: false },
    { name: "Meals", price: 150, selected: false }
  ]);

  const toggle = i => {
    const copy = [...items];
    copy[i].selected = !copy[i].selected;
    setItems(copy);
  };

  return (
    <div>
      <h3>Select what you ate</h3>
      {items.map((item, i) => (
        <div key={i}>
          <input type="checkbox" onChange={() => toggle(i)} />
          {item.name} – ₹{item.price}
        </div>
      ))}
      <button>Confirm</button>
    </div>
  );
}
