import React, { useEffect, useRef, useState } from 'react';
import { Compass, Send, MapPin, MessageCircle, Plane, Star, ShieldCheck, Clock, Menu, Plus, ThumbsUp, ThumbsDown, MessageSquare, Trash2 } from 'lucide-react';

const API = import.meta.env.VITE_API_URL || 'http://localhost:8000';
const STORAGE_KEY = 'travelmate.conversations.v1';
const WELCOME_MESSAGE = {
  role: 'assistant',
  content: "Hi! I'm TravelMate, your Malaysia travel companion. Ask me about destinations, attractions, transport and practical travel tips."
};

const places = [
  ['Kuala Lumpur', 'City lights, landmarks & urban escapes', '🏙️', 'What are the most popular attractions in Kuala Lumpur?'],
  ['Melaka', 'Heritage streets and local flavours', '🏛️', 'What is Melaka famous for?'],
  ['Penang', 'Street art, culture and food trails', '🎨', 'What is Penang best known for?'],
  ['Langkawi', 'Island views and coastal adventures', '🏝️', 'What activities are popular in Langkawi?'],
  ['Cameron Highlands', 'Tea estates and cool mountain air', '🍃', 'What is Cameron Highlands known for?']
];

const starters = [
  ['Getting around Kuala Lumpur', 'How can I get around Kuala Lumpur?'],
  ['Melaka local food', 'What local food should I try in Melaka?'],
  ['Penang without a car', 'How can I travel around Penang without a car?'],
  ['Packing for Cameron Highlands', 'What should I pack for Cameron Highlands?']
];

function createId() {
  return globalThis.crypto?.randomUUID?.() || `tm-${Date.now()}-${Math.random().toString(36).slice(2)}`;
}

function createConversation() {
  const now = Date.now();
  return {
    id: createId(),
    title: 'New conversation',
    messages: [{ ...WELCOME_MESSAGE }],
    mode: 'dataset',
    createdAt: now,
    updatedAt: now
  };
}

function readConversationState() {
  const fresh = createConversation();
  try {
    const saved = JSON.parse(localStorage.getItem(STORAGE_KEY) || 'null');
    if (Array.isArray(saved?.conversations)) {
      const conversations = saved.conversations
        .filter(item => item && typeof item.id === 'string' && Array.isArray(item.messages))
        .map(item => ({
          ...item,
          title: typeof item.title === 'string' ? item.title : 'New conversation',
          mode: item.mode || 'dataset',
          createdAt: item.createdAt || Date.now(),
          updatedAt: item.updatedAt || item.createdAt || Date.now()
        }));
      if (conversations.length) {
        const activeId = conversations.some(item => item.id === saved.activeId)
          ? saved.activeId
          : conversations[0].id;
        return { conversations, activeId };
      }
    }
  } catch (error) {
    console.warn('TravelMate could not read saved conversations.', error);
  }
  return { conversations: [fresh], activeId: fresh.id };
}

function makeTitle(messages) {
  const firstQuestion = messages.find(message => message.role === 'user')?.content?.trim();
  if (!firstQuestion) return 'New conversation';
  return firstQuestion.length > 34 ? `${firstQuestion.slice(0, 34).trim()}…` : firstQuestion;
}

function formatDate(timestamp) {
  if (!timestamp) return '';
  return new Intl.DateTimeFormat(undefined, { month: 'short', day: 'numeric' }).format(new Date(timestamp));
}

export default function App() {
  const [conversationState, setConversationState] = useState(readConversationState);
  const [value, setValue] = useState('');
  const [busySessions, setBusySessions] = useState([]);
  const [health, setHealth] = useState(false);
  const [rating, setRating] = useState(0);
  const [comment, setComment] = useState('');
  const [feedbackStatus, setFeedbackStatus] = useState('');
  const [menu, setMenu] = useState(false);
  const end = useRef(null);

  const { conversations, activeId } = conversationState;
  const activeConversation = conversations.find(item => item.id === activeId) || conversations[0];
  const messages = activeConversation?.messages || [{ ...WELCOME_MESSAGE }];
  const busy = activeConversation ? busySessions.includes(activeConversation.id) : false;
  const mode = activeConversation?.mode || 'dataset';

  useEffect(() => {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(conversationState));
    } catch (error) {
      console.warn('TravelMate could not save conversations in this browser.', error);
    }
  }, [conversationState]);

  useEffect(() => {
    fetch(API + '/health')
      .then(response => response.json())
      .then(data => setHealth(data.status === 'ok'))
      .catch(() => setHealth(false));
  }, []);

  useEffect(() => {
    const element = end.current;
    if (element && typeof element.scrollIntoView === 'function') {
      element.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    }
  }, [messages, busy, activeId]);

  function updateConversation(conversationId, updater) {
    setConversationState(current => ({
      ...current,
      conversations: current.conversations.map(conversation => {
        if (conversation.id !== conversationId) return conversation;
        return { ...updater(conversation), updatedAt: Date.now() };
      })
    }));
  }

  function startNewChat() {
    const conversation = createConversation();
    setConversationState(current => ({
      conversations: [conversation, ...current.conversations],
      activeId: conversation.id
    }));
    setValue('');
    setRating(0);
    setComment('');
  }

  function deleteConversation(event, conversationId) {
    event.stopPropagation();
    const conversation = conversations.find(item => item.id === conversationId);
    const title = conversation?.title || 'this conversation';
    if (!window.confirm(`Delete "${title}"? This only removes it from this browser.`)) return;

    const remaining = conversations.filter(item => item.id !== conversationId);
    if (remaining.length) {
      const nextActiveId = activeId === conversationId ? remaining[0].id : activeId;
      setConversationState({ conversations: remaining, activeId: nextActiveId });
    } else {
      const fresh = createConversation();
      setConversationState({ conversations: [fresh], activeId: fresh.id });
    }
  }

  async function send(text = value) {
    const question = text.trim();
    if (!question || !activeConversation || busy) return;

    const conversationId = activeConversation.id;
    const previousMessages = activeConversation.messages;
    const nextMessages = [...previousMessages, { role: 'user', content: question }];

    setValue('');
    updateConversation(conversationId, conversation => ({
      ...conversation,
      title: makeTitle(nextMessages),
      messages: nextMessages
    }));
    setBusySessions(current => current.includes(conversationId) ? current : [...current, conversationId]);

    try {
      const response = await fetch(API + '/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          message: question,
          session_id: conversationId,
          history: previousMessages.slice(-8)
        })
      });
      if (!response.ok) throw new Error(`API request failed (${response.status})`);
      const data = await response.json();
      updateConversation(conversationId, conversation => ({
        ...conversation,
        mode: data.mode || 'dataset',
        messages: [...conversation.messages, { role: 'assistant', content: data.answer, meta: data }]
      }));
    } catch (error) {
      updateConversation(conversationId, conversation => ({
        ...conversation,
        messages: [...conversation.messages, {
          role: 'assistant',
          content: 'I can’t reach the TravelMate server right now. Please check the API deployment and try again.'
        }]
      }));
    } finally {
      setBusySessions(current => current.filter(id => id !== conversationId));
    }
  }

  async function submitFeedback() {
    if (!rating || !activeConversation) {
      setFeedbackStatus('Please select a star rating before sending.');
      return;
    }

    setFeedbackStatus('Sending feedback…');
    try {
      const response = await fetch(API + '/api/feedback', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ session_id: activeConversation.id, rating, comment })
      });
      if (!response.ok) {
        throw new Error(`Feedback request failed (HTTP ${response.status}).`);
      }

      const data = await response.json();
      if (!data.accepted) {
        setFeedbackStatus(data.message || 'Feedback could not be saved. Please try again later.');
        return;
      }

      setComment('');
      setRating(0);
      setFeedbackStatus('Thank you — your feedback was submitted.');
    } catch (error) {
      console.warn('TravelMate feedback could not be submitted.', error);
      setFeedbackStatus('Could not submit feedback. Please try again later.');
    }
  }

  const orderedConversations = [...conversations].sort((a, b) => b.updatedAt - a.updatedAt);

  return <div className="app">
    <header className="top">
      <a className="brand" href="#"><span className="brandmark"><Compass /></span><span>TravelMate<span className="ai"> AI</span><small>EXPLORE MALAYSIA</small></span></a>
      <nav><a href="#destinations">Destinations</a><a href="#chat">AI Assistant</a><a href="#about">About</a></nav>
      <div className="topright" role="status" aria-live="polite" aria-atomic="true"><span className={'status ' + (health ? 'online' : 'offline')} aria-hidden="true"></span>{health ? 'API connected' : 'API offline'}<button className="menubtn" onClick={() => setMenu(!menu)} aria-label="Toggle navigation"><Menu /></button></div>
    </header>

    <main>
      <section className="hero">
        <div className="herotext"><div className="eyebrow"><span /> YOUR PERSONAL MALAYSIA TRAVEL GUIDE</div><h1>Every journey<br />starts with <em>curiosity.</em></h1><p>Discover places, plan smarter routes and get inspired to explore Malaysia — with your AI travel companion.</p><a className="primary" href="#chat">Ask TravelMate <MessageCircle size={17} /></a><div className="trust"><ShieldCheck size={16} /> Uses 49 curated Malaysia travel Q&A references</div></div>
        <div className="heroart"><div className="sun" /><div className="mountain m1" /><div className="mountain m2" /><div className="tower"><i /><i /><i /></div><div className="artlabel"><MapPin size={15} /> MALAYSIA, YOUR WAY</div></div>
      </section>

      <section id="destinations" className="dest">
        <div className="sectionhead"><div><div className="eyebrow">FIND YOUR NEXT ESCAPE</div><h2>Explore destinations</h2></div><span className="muted">5 places to get you started</span></div>
        <div className="places">{places.map(place => <button className="place" key={place[0]} onClick={() => send(place[3])}><span className="placeemoji">{place[2]}</span><b>{place[0]}</b><small>{place[1]}</small><span className="arrow">↗</span></button>)}</div>
      </section>

      <section id="chat" className="chatsection">
        <div className="chatintro"><div className="eyebrow">YOUR TRAVEL ASSISTANT</div><h2>Where shall we<br /><em>go next?</em></h2><p>Choose a suggested question or ask about Malaysian destinations, attractions, transport and travel tips.</p><div className="feature"><MessageCircle /> Natural language questions</div><div className="feature"><ShieldCheck /> Clear when information is unavailable</div><div className="feature"><Clock /> Response time and retrieval details</div></div>

        <div className="chatworkspace">
          <aside className="historypanel" aria-label="Conversation history">
            <div className="historyhead"><div><b>Conversations</b><small>{conversations.length} saved</small></div><button className="newchat" onClick={startNewChat} aria-label="Start a new chat" title="New chat"><Plus size={15} /><span>New</span></button></div>
            <div className="historylist">
              {orderedConversations.map(conversation => <div className={'historyitem ' + (conversation.id === activeConversation.id ? 'active' : '')} key={conversation.id}>
                <button className="selectchat" onClick={() => { setConversationState(current => ({ ...current, activeId: conversation.id })); setRating(0); setComment(''); }} aria-current={conversation.id === activeConversation.id ? 'page' : undefined}>
                  <MessageSquare size={14} /><span className="historytitle">{conversation.title || 'New conversation'}<small>{formatDate(conversation.updatedAt)}</small></span>
                </button>
                <button className="deletechat" aria-label={`Delete ${conversation.title || 'conversation'}`} title="Delete conversation" onClick={event => deleteConversation(event, conversation.id)}><Trash2 size={13} /></button>
              </div>)}
            </div>
            <div className="historyhint">Saved in this browser only.</div>
          </aside>

          <div className="chatbox" role="region" aria-label="TravelMate chat assistant">
            <div className="chathead"><div className="avatar"><Compass /></div><div><b>TravelMate AI</b><small><span className={'status ' + (health ? 'online' : 'offline')} /> Malaysia Travel Assistant</small></div><span className="mode" aria-label={mode === 'gemini' ? 'Response mode: Gemini AI' : 'Response mode: dataset' }>{mode === 'gemini' ? 'GEMINI AI' : 'DATASET MODE'}</span></div>
            <div className="messages" role="log" aria-label="Conversation messages" aria-live="polite" aria-relevant="additions text" aria-busy={busy}>
              {messages.map((message, index) => <div className={'msg ' + message.role} key={activeId + '-' + index}><div className="bubble">{message.content}</div>{message.meta && <small className="meta">Retrieved {message.meta.sources?.length || 0} source(s) · {message.meta.latency_ms} ms</small>}</div>)}
              {busy && <div className="msg assistant"><div className="bubble typing" role="status" aria-live="polite">TravelMate is thinking <i aria-hidden="true" /><i aria-hidden="true" /><i aria-hidden="true" /></div></div>}
              <div ref={end} />
            </div>
            <div className="suggestions">{starters.map(([label, question]) => <button key={label} onClick={() => send(question)} disabled={busy}>{label}</button>)}</div>
            <form className="composer" onSubmit={event => { event.preventDefault(); send(); }}><label className="sr-only" htmlFor="travelmate-question">Ask TravelMate a question</label><input id="travelmate-question" value={value} onChange={event => setValue(event.target.value)} placeholder="Ask about your next Malaysian adventure..." maxLength={2000} /><button type="submit" disabled={!value.trim() || busy} aria-label="Send message"><Send size={18} /></button></form>
            <div className="chatfoot">TravelMate provides general information, not live bookings, prices or emergency services.</div>
          </div>
        </div>
      </section>

      <section className="feedback"><div><div className="eyebrow">HELP US IMPROVE</div><h3>How was your experience?</h3><p>Your feedback helps us improve TravelMate.</p></div><div className="rating">{[1, 2, 3, 4, 5].map(number => <button type="button" className={rating >= number ? 'selected' : ''} onClick={() => { setRating(number); setFeedbackStatus(''); }} key={number} aria-label={`Rate ${number} out of 5`}><Star fill="currentColor" /></button>)}<input value={comment} onChange={event => setComment(event.target.value)} placeholder="Optional comment" aria-label="Optional feedback comment" /><button type="button" className="sendfeedback" onClick={submitFeedback}>Send</button><small className="feedback-status" role="status" aria-live="polite">{feedbackStatus}</small></div></section>
      <section id="about" className="disclaimer"><ShieldCheck /><div><b>Travel responsibly</b><p>Information may change. Always verify schedules, opening hours, entry requirements and prices through official providers before travelling.</p></div></section>
    </main>
    <footer><a className="brand" href="#"><span className="brandmark"><Compass /></span><span>TravelMate<span className="ai"> AI</span><small>EXPLORE MALAYSIA</small></span></a><span>Built for CSC649 · Malaysia Travel & Tourism</span><span>© 2026 TravelMate</span></footer>
  </div>;
}
