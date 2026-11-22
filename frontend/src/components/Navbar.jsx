import { useAuth } from "../context/AuthContext";
import { Link, useNavigate } from "react-router-dom";

export default function Navbar() {
  const { user, logout } = useAuth();
  const navigate = useNavigate();

  const handelLogout = () => {
    logout();
    navigate("/login");
  };
  return (
    <nav className="navbar navbar-dark bg-primary mb-4">
      <div className="container">
        <Link className="navbar-brand" to="/">
          Todo
        </Link>
        {user ? (
          <>
            <div className="d-flex align-items-center">
              <span className="text-white me-3">{user.email}</span>
              <button
                className="btn btn-sm btn-outline-light"
                onClick={handelLogout}
              >
                Logout
              </button>
            </div>
          </>
        ) : (
          <>
            <Link to="/login" className="btn btn-sm btn-outline-light me-2">
              Login
            </Link>
            <Link to="/registr" className="btn btn-sm btn-light">
              Registr
            </Link>
          </>
        )}
      </div>
    </nav>
  );
}
