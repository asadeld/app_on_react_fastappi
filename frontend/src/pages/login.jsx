import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";
export default function Login() {
  const { login } = useAuth();
  const navigate = useNavigate();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [Error, setEror] = useState("");
  const submit = async (e) => {
    e.preventDefault();
    setEror("");
    try {
      await login(email, password);
      navigate("/");
    } catch (err) {
      setEror(err.response?.data?.detail || "ошибка входа");
    }
  };

  return (
    <div className="container">
      <div className="card shadow-sm p-4">
        <h4 className="text-center mb-3">Login</h4>
        {Error && <div className="alert alert-danger">{Error}</div>}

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
        <p>
          <Link to="/registr">Register</Link>
        </p>
      </div>
    </div>
  );
}
