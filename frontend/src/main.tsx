import React, { useState } from 'react';
import { createRoot } from 'react-dom/client';
import { Send, Settings, Moon } from 'lucide-react';
import './styles.css';

type Message = { role: 'user' | 'assistant'; content: string };

function App() {
  const [messages, setMessages] = useState<Message[]>([{ role: 'assistant', content: 'Hello! Choose a provider and start chatting.' }]);
  const [message, setMessage] = useState('');
  const [provider, setProvider] = useState('openai-compatible');
  const [model, setModel] = useState('gpt-4.1-mini');

  async function send() {
    if (!message.trim()) return;
    const userMessage = message;
    setMessages((items) => [...items, { role: 'user', content: userMessage }, { role: 'assistant', content: '' }]);
    setMessage('');
    const response = await fetch('/api/v1/chat/stream', {
      method: 'POST', headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message: userMessage, provider, model, stream: true })
    });
    const reader = response.body?.getReader();
    const decoder = new TextDecoder();
    if (!reader) return;
    while (true) {
      const { done, value } = await reader.read();
      if (done) break;
      const text = decoder.decode(value).replaceAll('data: ', '').replaceAll('\n\n', '');
      setMessages((items) => items.map((item, index) => index === items.length - 1 ? { ...item, content: item.content + text } : item));
    }
  }

  return <main className="app">
    <aside className="sidebar"><h1>Assistant</h1><button>New chat</button><button>Memories</button><button>Plugins</button></aside>
    <section className="chat"><header><Moon /> <select value={provider} onChange={e => setProvider(e.target.value)}><option>openai-compatible</option><option>ollama</option><option>anthropic</option><option>gemini</option><option>openrouter</option><option>lm-studio</option></select><input value={model} onChange={e => setModel(e.target.value)} /><Settings /></header>
      <div className="messages">{messages.map((m, i) => <article key={i} className={m.role}><b>{m.role}</b><p>{m.content}</p></article>)}</div>
      <footer><textarea value={message} onChange={e => setMessage(e.target.value)} onKeyDown={e => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); void send(); } }} placeholder="Ask anything, upload files, or use tools..."/><button onClick={send}><Send /></button></footer>
    </section>
  </main>;
}

createRoot(document.getElementById('root')!).render(<App />);
