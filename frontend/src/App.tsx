import { useEffect, useState } from "react";
import "./App.css";

function App() {
  const [message, setMessage] = useState("Connecting to DevLens...");
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetch("http://127.0.0.1:8000/api/v1/test")
      .then((response) => {
        if (!response.ok) {
          throw new Error("Backend request failed");
        }
        return response.json();
      })
      .then((data) => {
        setMessage(data.message);
      })
      .catch((error) => {
        console.error("Connection error:", error);
        setMessage("Could not connect to the backend.");
      })
      .finally(() => {
        setLoading(false);
      });
  }, []);

  return (
    <div>
      <h1>DevLens</h1>
      <p>Predictive Code Intelligence Platform</p>

      <h2>Backend Connection</h2>

      <p>{loading ? "Connecting..." : message}</p>
    </div>
  );
}

export default App;