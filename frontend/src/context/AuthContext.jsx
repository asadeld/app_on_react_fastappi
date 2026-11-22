import api from "../api";
import { createContext, useContext, useState, useEffect } from "react";

const AuthContext = createContext(null);
export function AuthProvider({ children }) {
  const [user, setuser] = useState(null);
  const [loading, setloading] = useState(true);
  useEffect(() => {
    const token = localStorage.getItem("token");
    if (!token) {
      setloading(false);
      return;
    }
    api
      .get("/api/auth/profile")
      .then((res) => setuser(res.data))
      .catch(() => localStorage.removeItem("token"))
      .finally(() => setloading(false));
  }, []);

  const login = async (email, password) => {
    const form = new URLSearchParams({ username: email, password });
    const { data } = await api.post("/api/auth/auth", form);

    localStorage.setItem("token", data.token);
    const profile = await api.get("/api/auth/profile");
    setuser(profile.data);
  };

  const registr = async (email, password) => {
    const { data } = await api.post("/api/auth/registr", { email, password });
    localStorage.setItem("token", data.token);
    const profile = await api.get("/api/auth/profile");
    setuser(profile.data);
  };

  const logout = () => {
    localStorage.removeItem("token");
    setuser(null);
  };
  return (
    <AuthContext value={{ user, loading, login, registr, logout }}>
      {children}
    </AuthContext>
  );
}

export const useAuth = () => useContext(AuthContext);
