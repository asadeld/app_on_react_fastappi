import { Routes, Route, Navigate } from "react-router-dom";
import Navbar from "./components/Navbar";
import Registr from "./pages/Registr";
import Login from "./pages/login";
import { useAuth } from "./context/AuthContext";

export default function App() {
  return (
    <>
      <Navbar />
      <Routes>
        <Route path="/registr" element={<Registr />} />
        <Route path="/login" element={<Login />} />
      </Routes>
    </>
  );
}
