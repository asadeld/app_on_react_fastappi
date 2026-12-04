export default function TodoItem({ todo, onToggle, onDelete }) {
  return (
    <li className="list-group-item d-flex align-items-center">
      <input
        type="checkbox"
        className="form-check-input me-3"
        checked={todo.done}
        onChange={() => onToggle(todo.id)}
      />
      <span
        className={
          todo.done
            ? "text-decoration-line-through text-muted flex-grow-1"
            : "flex-grow-1"
        }
      >
        {todo.title}
      </span>
      <button
        className="btn btn-sm btn-outline-danger"
        onClick={() => onDelete(todo.id)}
      >
        ✕
      </button>
    </li>
  );
}
