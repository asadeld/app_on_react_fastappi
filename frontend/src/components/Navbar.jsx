import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

export default function Navbar() {
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate("/login");
  };

  return (
    <nav className="navbar navbar-dark bg-primary mb-4">
      <div className="container">
        <Link className="navbar-brand" to="/">
          Todo
        </Link>
        {user && (
          <div className="d-flex align-items-center">
            <span className="text-white me-3">{user.email}</span>
            <button
              className="btn btn-sm btn-outline-light"
              onClick={handleLogout}
            >
              Выйти
            </button>
          </div>
        )}
      </div>
    </nav>
  );
}
