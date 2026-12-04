import { useEffect, useState } from "react";
import api from "../api";
import TodoItem from "../components/TodoItem";

export default function Todos() {
  const [todos, setTodos] = useState([]);
  const [title, setTitle] = useState("");

  const load = async () => {
    const { data } = await api.get("/api/todos");
    setTodos(data);
  };

  useEffect(() => {
    load();
  }, []);

  const add = async (e) => {
    e.preventDefault();
    if (!title.trim()) return;
    const { data } = await api.post("/api/todos", { title });
    setTodos([...todos, data]);
    setTitle("");
  };

  const toggle = async (id) => {
    const { data } = await api.patch(`/api/todos/${id}`);
    setTodos(todos.map((t) => (t.id === id ? data : t)));
  };

  const remove = async (id) => {
    await api.delete(`/api/todos/${id}`);
    setTodos(todos.filter((t) => t.id !== id));
  };

  return (
    <div className="container" style={{ maxWidth: 600 }}>
      <form onSubmit={add} className="input-group mb-3">
        <input
          className="form-control"
          placeholder="Новая задача..."
          value={title}
          onChange={(e) => setTitle(e.target.value)}
        />
        <button className="btn btn-primary">Добавить</button>
      </form>

      <ul className="list-group">
        {todos.length === 0 && (
          <li className="list-group-item text-center text-muted">
            Задач пока нет
          </li>
        )}
        {todos.map((t) => (
          <TodoItem key={t.id} todo={t} onToggle={toggle} onDelete={remove} />
        ))}
      </ul>
    </div>
  );
}
