import React, { useState, useRef, useEffect } from 'react';
import './ChatAssistant.css';

export default function ChatAssistant() {
  const [messages, setMessages] = useState([
    {
      id: 'welcome',
      text: "Hello! How can I help you today? I'm equipped to handle a variety of BigQuery-related tasks.",
      sender: 'agent'
    }
  ]);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  
  // FIX 1: Default to 'user-123' with a hyphen to align with your FastAPI schema
  const [sessionId, setSessionId] = useState(() => {
    return localStorage.getItem('active_ops_session_id') || 'user-123';
  });
  
  const chatEndRef = useRef(null);

  // CHANGE THIS to your Cloud Run URL when you deploy the backend to production!
  const BACKEND_URL = 'http://localhost:8080/chat';

  // Automatically scroll the chat window to the bottom when new messages arrive
  useEffect(() => {
    chatEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, loading]);

  const handleNewChat = () => {
    localStorage.removeItem('active_ops_session_id');
    setSessionId('user-123'); // Confirmed hyphen format
    setMessages([
      {
        id: 'welcome',
        text: "Started a fresh session. How can I assist you with BigQuery tasks now?",
        sender: 'agent'
      }
    ]);
  };

  const handleSend = async (e) => {
    e.preventDefault();
    const trimmedInput = input.trim();
    if (!trimmedInput || loading) return;

    // 1. Add user message to the UI stream
    const userMessage = {
      id: `user-${Date.now()}`,
      text: trimmedInput,
      sender: 'user'
    };
    
    setMessages((prev) => [...prev, userMessage]);
    setInput('');
    setLoading(true);

    try {
      // 2. HTTP POST payload sent to your FastAPI route
      const response = await fetch(BACKEND_URL, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          message: trimmedInput,
          session_id: sessionId,
          user_id: 'user-123' // Confirmed hyphen format
        })
      });

      const data = await response.json();

      if (response.ok) {
        // 3. Capture the Google Vertex AI Session ID for consecutive memory turns
        setSessionId(data.session_id);
        localStorage.setItem('active_ops_session_id', data.session_id);

        // 4. Append the Agent answer to the UI stream
        setMessages((prev) => [
          ...prev,
          { id: `agent-${Date.now()}`, text: data.response, sender: 'agent' }
        ]);
      } else {
        setMessages((prev) => [
          ...prev,
          { id: `err-${Date.now()}`, text: `Error: ${data.detail || 'Failed response'}`, sender: 'error' }
        ]);
      }
    } catch (error) {
      setMessages((prev) => [
        ...prev,
        { id: `err-${Date.now()}`, text: 'Network connection error. Is your FastAPI service running?', sender: 'error' }
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="chat-layout">
      <div className="chat-wrapper">
        
        {/* Header containing Session Status Bar & Actions */}
        <header className="chat-header">
          <div className="header-title">
            <span className="bot-icon">🤖</span>
            <h3>Ops Assistant</h3>
          </div>
          <div style={{ display: 'flex', alignItems: 'center', gap: '10px' }}>
            {/* FIX 2: Updated conditions to look for 'user-123' instead of 'user_123' */}
            <span className={`session-tag ${sessionId !== 'user-123' ? 'active' : ''}`}>
              {sessionId === 'user-123' ? 'New Session' : `Session: ${sessionId.substring(0, 8)}...`}
            </span>
            
            {/* FIX 3: Actually render the interactive clean/reset button element */}
            {sessionId !== 'user-123' && (
              <button type="button" onClick={handleNewChat} className="clear-session-btn" style={{ padding: '4px 8px', fontSize: '12px', cursor: 'pointer' }}>
                🔄 New Chat
              </button>
            )}
          </div>
        </header>

        {/* Message Thread Body */}
        <div className="chat-body">
          {messages.map((msg) => (
            <div key={msg.id} className={`msg-row ${msg.sender}-row`}>
              <div className={`msg-bubble ${msg.sender}-bubble`}>
                {msg.text}
              </div>
            </div>
          ))}
          
          {/* Dynamic Loading Thinking Bubble */}
          {loading && (
            <div className="msg-row agent-row">
              <div className="msg-bubble agent-bubble loading-bubble">
                <span className="dot"></span>
                <span className="dot"></span>
                <span className="dot"></span>
              </div>
            </div>
          )}
          <div ref={chatEndRef} />
        </div>

        {/* Action Form Footer */}
        <form onSubmit={handleSend} className="chat-footer">
          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Type your message here..."
            disabled={loading}
          />
          <button type="submit" disabled={!input.trim() || loading}>
            Send
          </button>
        </form>

      </div>
    </div>
  );
}