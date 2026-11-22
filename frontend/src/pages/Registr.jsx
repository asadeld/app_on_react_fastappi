import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

export default function Registr() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setEror] = useState("");
  const navigate = useNavigate();
  const { registr } = useAuth();

  const submit = async (e) => {
    e.preventDefault();
    setEror("");
    try {
      await registr(email, password);
      navigate("/");
    } catch (err) {
      setEror(err.response?.data?.detail || "Error");
    }
  };
  return (
    <div className="container">
      <div className="card shadow-sm p-4">
        <h4 className="text-center mb-3">Register</h4>
        {error && <div className="alert alert-danger">{error}</div>}

        <form onSubmit={submit}>
          <input
            type="email"
            className="form-control mb-2"
            placeholder="Email"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            required
          />
          <input
            type="password"
            className="form-control mb-3"
            placeholder="Password"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            required
          />
          <button className="btn btn-primary w-100">Create</button>
        </form>
      </div>
    </div>
  );
}
