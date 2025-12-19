import { useState } from "react";
import { api } from "../api/api";

export default function Login() {
  const [phone, setPhone] = useState("");

  const login = async () => {
    await api("/users/register", "POST", {
      name: "User",
      phone,
      password: "1234"
    });
    window.location = "/dashboard";
  };

  return (
    <div>
      <h2>Welcome to SocialTab</h2>
      <input placeholder="Phone number" onChange={e => setPhone(e.target.value)} />
      <button onClick={login}>Continue</button>
    </div>
  );
}
