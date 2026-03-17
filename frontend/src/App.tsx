import { useState, useRef, useEffect } from "react";
import axios from "axios";
import "./App.css";

interface Message {
  role: "user" | "assistant";
  content: string;
}

const API_URL = "http://localhost:8000";

function App() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const bottomRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  const sendMessage = async () => {
    if (!input.trim() || loading) return;

    const userMessage: Message = { role: "user", content: input };
    setMessages((prev) => [...prev, userMessage]);
    setInput("");
    setLoading(true);

    try {
      const res = await axios.post(`${API_URL}/ask`, { question: input });
      const botMessage: Message = {
        role: "assistant",
        content: res.data.answer,
      };
      setMessages((prev) => [...prev, botMessage]);
    } catch (err) {
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: "⚠️ Server se connect nahi ho paya. Backend chal raha hai?",
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  const clearChat = async () => {
    await axios.delete(`${API_URL}/clear`);
    setMessages([]);
  };

  const handleKeyDown = (e: React.KeyboardEvent) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      sendMessage();
    }
  };

  return (
    <div className="app">
      {/* Sidebar */}
      <aside className="sidebar">
        <div className="sidebar-logo">
          <span className="logo-icon">⚕️</span>
          <span className="logo-text">MediChat</span>
        </div>
        <p className="sidebar-subtitle">AI Medical Assistant</p>
        <div className="sidebar-info">
          <div className="info-card">
            <span className="info-icon">📚</span>
            <span>Medical Encyclopedia</span>
          </div>
          <div className="info-card">
            <span className="info-icon">🤖</span>
            <span>Powered by LLaMA 3</span>
          </div>
          <div className="info-card">
            <span className="info-icon">🔍</span>
            <span>RAG Pipeline</span>
          </div>
        </div>
        <button className="clear-btn" onClick={clearChat}>
          🗑️ Clear Chat
        </button>
        <p className="disclaimer">
          ⚠️ For informational purposes only. Not a substitute for professional
          medical advice.
        </p>
      </aside>

      {/* Main Chat */}
      <main className="chat-area">
        <header className="chat-header">
          <h1>Medical Assistant</h1>
          <span className="status-dot">● Online</span>
        </header>

        <div className="messages">
          {messages.length === 0 && (
            <div className="welcome">
              <div className="welcome-icon">🏥</div>
              <h2>How can I help you today?</h2>
              <p>Ask any medical question from the encyclopedia</p>
              <div className="suggestions">
                {[
                  "What is diabetes?",
                  "Symptoms of hypertension?",
                  "What causes fever?",
                  "What is pneumonia?",
                ].map((q) => (
                  <button
                    key={q}
                    className="suggestion-chip"
                    onClick={() => setInput(q)}
                  >
                    {q}
                  </button>
                ))}
              </div>
            </div>
          )}

          {messages.map((msg, i) => (
            <div key={i} className={`message ${msg.role}`}>
              <div className="message-avatar">
                {msg.role === "user" ? "👤" : "⚕️"}
              </div>
              <div className="message-bubble">
                <p>{msg.content}</p>
              </div>
            </div>
          ))}

          {loading && (
            <div className="message assistant">
              <div className="message-avatar">⚕️</div>
              <div className="message-bubble typing">
                <span></span>
                <span></span>
                <span></span>
              </div>
            </div>
          )}
          <div ref={bottomRef} />
        </div>

        {/* Input */}
        <div className="input-area">
          <textarea
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={handleKeyDown}
            placeholder="Ask a medical question... (Enter to send)"
            rows={1}
            disabled={loading}
          />
          <button
            className="send-btn"
            onClick={sendMessage}
            disabled={loading || !input.trim()}
          >
            {loading ? "⏳" : "➤"}
          </button>
        </div>
      </main>
    </div>
  );
}

export default App;