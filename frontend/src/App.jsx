import { useEffect, useRef, useState } from "react";
import "./App.css";
import { FiMic, FiPaperclip, FiSend } from "react-icons/fi";

const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

function App() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const chatEndRef = useRef(null);

  // ==============================
  // SEND MESSAGE
  // ==============================

  const sendMessage = async () => {
    if (!input.trim()) return;

    const question = input.trim();

    setMessages((prev) => [
      ...prev,
      { text: question, sender: "user" },
    ]);

    setInput("");
    setLoading(true);

    try {
      const response = await fetch(`${API_URL}/chat`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ question }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.error || "Request failed");
      }

      setMessages((prev) => [
        ...prev,
        {
          text: data.answer || "No answer returned.",
          sender: "bot",
        },
      ]);
    } catch (error) {
      setMessages((prev) => [
        ...prev,
        {
          text: "⚠️ Unable to connect to the backend.",
          sender: "bot",
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  // ==============================
  // PDF UPLOAD
  // ==============================

  const handleFileUpload = async (event) => {
    const file = event.target.files[0];

    if (!file) return;

    const formData = new FormData();
    formData.append("file", file);

    setMessages((prev) => [
      ...prev,
      {
        text: "📄 Uploading PDF...",
        sender: "bot",
      },
    ]);

    try {
      const response = await fetch(`${API_URL}/upload`, {
        method: "POST",
        body: formData,
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.error || "Upload failed");
      }

      setMessages((prev) => [
        ...prev,
        {
          text: `✅ ${data.message}`,
          sender: "bot",
        },
      ]);
    } catch (error) {
      setMessages((prev) => [
        ...prev,
        {
          text: "❌ PDF upload failed.",
          sender: "bot",
        },
      ]);
    }

    event.target.value = "";
  };

  // ==============================
  // AUTO SCROLL
  // ==============================

  useEffect(() => {
    chatEndRef.current?.scrollIntoView({
      behavior: "smooth",
    });
  }, [messages, loading]);

  return (
    <div className="app-container">
      <div className="chat-wrapper">

        <div className="chat-header">
          <h1>Finance Intelligence Assistant</h1>
          <p>AI-powered financial analysis and insights</p>
        </div>

        <div className="chat-box">
          {messages.map((msg, index) => (
            <div
              key={index}
              className={`message ${msg.sender}`}
            >
              {msg.text}
            </div>
          ))}

          {loading && (
            <div className="message bot">
              Typing...
            </div>
          )}

          <div ref={chatEndRef} />
        </div>

        <div className="input-section">

          <div className="icon-group">

            <label className="icon">
              <FiPaperclip />

              <input
                type="file"
                accept=".pdf"
                style={{ display: "none" }}
                onChange={handleFileUpload}
              />
            </label>

            <FiMic className="icon" />

          </div>

          <input
            type="text"
            placeholder="Ask your financial question..."
            value={input}
            onChange={(event) => setInput(event.target.value)}
            onKeyDown={(event) => {
              if (event.key === "Enter") {
                sendMessage();
              }
            }}
          />

          <button
            className="send-btn"
            onClick={sendMessage}
            disabled={loading}
          >
            <FiSend />
          </button>

        </div>

      </div>
    </div>
  );
}

export default App;