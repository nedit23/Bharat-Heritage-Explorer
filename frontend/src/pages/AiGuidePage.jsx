import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { Sparkles, Send, MapPin, ExternalLink, Volume2, VolumeX, Loader2, ShieldCheck } from 'lucide-react';
import { askAiAssistant, fetchCities } from '../api/client';
import { useLanguage } from '../i18n/LanguageContext';
import SourceBadge from '../components/SourceBadge';

const SAMPLE_QUESTIONS = [
  'What historical places are near me?',
  'What is the history of Mysore Palace?',
  'What traditional techniques were used at Golconda Fort?',
  'Tell me about Jantar Mantar in Jaipur',
  'What can I explore in Varanasi in four hours?',
  'Are there lesser-known heritage places in Assam or Meghalaya?',
];

export default function AiGuidePage() {
  const { language, t, isSpeaking, speakText, stopSpeaking } = useLanguage();
  const [cities, setCities] = useState([]);
  const [selectedCitySlug, setSelectedCitySlug] = useState('all');
  const [messages, setMessages] = useState([
    {
      role: 'assistant',
      text:
        'Namaskara! I am your AI Heritage Tourist Guide. Ask me about monuments across Mysuru, Hampi, Jaipur, Varanasi, Madurai, Hyderabad, Delhi, Northeast India, or any state in our verified database.',
      mode: 'grounded_fallback_rag',
      citations: [],
      matchedPlaces: [],
    },
  ]);
  const [input, setInput] = useState('');
  const [useGps, setUseGps] = useState(false);
  const [coords, setCoords] = useState(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    fetchCities().then(setCities).catch(() => {});
  }, []);

  const toggleGps = () => {
    if (useGps) {
      setUseGps(false);
      setCoords(null);
      return;
    }
    if (!navigator.geolocation) return;
    navigator.geolocation.getCurrentPosition(
      (pos) => {
        setCoords({ lat: pos.coords.latitude, lng: pos.coords.longitude });
        setUseGps(true);
      },
      () => {
        setCoords({ lat: 12.3039, lng: 76.6547 });
        setUseGps(true);
      }
    );
  };

  const sendQuestion = async (questionText) => {
    const q = questionText.trim();
    if (!q || loading) return;

    setMessages((prev) => [...prev, { role: 'user', text: q }]);
    setInput('');
    setLoading(true);

    try {
      const res = await askAiAssistant({
        question: q,
        city_slug: selectedCitySlug,
        lang: language,
        latitude: coords?.lat,
        longitude: coords?.lng,
      });
      setMessages((prev) => [
        ...prev,
        {
          role: 'assistant',
          text: res.answer,
          mode: res.mode,
          citations: res.citations || [],
          matchedPlaces: res.matched_places || [],
          disclaimer: res.disclaimer,
        },
      ]);
    } catch (err) {
      setMessages((prev) => [
        ...prev,
        {
          role: 'assistant',
          text: err.response?.data?.error || 'Sorry, I could not reach the heritage assistant service.',
          citations: [],
          matchedPlaces: [],
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    sendQuestion(input);
  };

  return (
    <div className="mx-auto max-w-5xl px-4 py-8 sm:px-6 lg:px-8 space-y-6">
      <div className="flex flex-col sm:flex-row sm:items-end justify-between gap-4">
        <div>
          <div className="inline-flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-heritage-gold mb-1">
            <Sparkles className="w-4 h-4" /> Module 7 &bull; Pan-India RAG Guide
          </div>
          <h1 className="font-serif text-3xl font-bold text-heritage-brown">AI Tourist Assistant</h1>
          <p className="text-sm text-heritage-muted mt-1">
            Knowledge-grounded heritage answers across every Indian state with verified source citations.
          </p>
        </div>

        <div className="flex flex-wrap items-center gap-2">
          <select
            value={selectedCitySlug}
            onChange={(e) => setSelectedCitySlug(e.target.value)}
            className="rounded-lg border border-sandstone-300 bg-ivory-50 px-3 py-2 text-xs font-medium text-heritage-brown"
          >
            <option value="all">All India (Auto-Detect City)</option>
            {cities.map((c) => (
              <option key={c.id} value={c.slug}>
                {c.name}, {c.state}
              </option>
            ))}
          </select>

          <button
            type="button"
            onClick={toggleGps}
            className={`heritage-btn-secondary !text-xs ${
              useGps ? '!border-heritage-gold !bg-sandstone-100' : ''
            }`}
          >
            <MapPin className="w-3.5 h-3.5 text-heritage-gold" />
            {useGps ? 'Location Active' : 'Share Coordinates'}
          </button>
        </div>
      </div>

      {/* Quick Prompts */}
      <div className="flex flex-wrap gap-2">
        {SAMPLE_QUESTIONS.map((q) => (
          <button
            key={q}
            type="button"
            onClick={() => sendQuestion(q)}
            className="rounded-full border border-sandstone-300 bg-ivory-50 px-3.5 py-1.5 text-xs font-medium text-heritage-brown hover:border-heritage-gold hover:bg-sandstone-100 transition-colors"
          >
            {q}
          </button>
        ))}
      </div>

      {/* Chat Thread */}
      <div className="heritage-card p-5 space-y-5 min-h-[420px] max-h-[560px] overflow-y-auto bg-ivory-50">
        {messages.map((msg, idx) => (
          <div
            key={idx}
            className={`flex flex-col ${msg.role === 'user' ? 'items-end' : 'items-start'}`}
          >
            <div
              className={`max-w-3xl rounded-2xl px-4 py-3.5 text-sm leading-relaxed ${
                msg.role === 'user'
                  ? 'bg-heritage-brown text-ivory-50'
                  : 'bg-sandstone-100/80 border border-sandstone-300 text-heritage-brown'
              }`}
            >
              {msg.role === 'assistant' && (
                <div className="flex flex-wrap items-center justify-between gap-2 mb-2 pb-1.5 border-b border-sandstone-300/70">
                  <div className="flex items-center gap-2">
                    <SourceBadge type="ai" />
                    {msg.mode && (
                      <span className="text-[11px] font-mono text-heritage-muted">
                        [{msg.mode}]
                      </span>
                    )}
                  </div>
                  <button
                    type="button"
                    onClick={() => (isSpeaking ? stopSpeaking() : speakText(msg.text))}
                    className="inline-flex items-center gap-1 text-xs font-medium text-heritage-brown hover:text-heritage-gold"
                  >
                    {isSpeaking ? <VolumeX className="w-3.5 h-3.5" /> : <Volume2 className="w-3.5 h-3.5" />}
                    {isSpeaking ? t.stopAudio : t.listenAudio}
                  </button>
                </div>
              )}

              <div className="whitespace-pre-line">{msg.text}</div>

              {msg.matchedPlaces && msg.matchedPlaces.length > 0 && (
                <div className="mt-3 pt-2 border-t border-sandstone-300/70 flex flex-wrap gap-1.5">
                  {msg.matchedPlaces.map((mp) => (
                    <Link
                      key={mp.id}
                      to={`/places/${mp.slug}`}
                      className="inline-flex items-center gap-1 rounded-md bg-ivory-50 border border-sandstone-300 px-2.5 py-1 text-xs font-semibold text-heritage-brown hover:border-heritage-gold"
                    >
                      <ShieldCheck className="w-3 h-3 text-heritage-sage" />
                      {mp.name}
                    </Link>
                  ))}
                </div>
              )}

              {msg.citations && msg.citations.length > 0 && (
                <div className="mt-3 pt-2 border-t border-sandstone-300/70">
                  <div className="text-[11px] font-semibold text-heritage-muted mb-1">
                    Verified Citations:
                  </div>
                  <div className="flex flex-wrap gap-1.5">
                    {msg.citations.slice(0, 4).map((cit, cIdx) => (
                      <a
                        key={cIdx}
                        href={cit.source_url}
                        target="_blank"
                        rel="noreferrer"
                        className="inline-flex items-center gap-1 rounded bg-ivory-50 px-2 py-0.5 text-[11px] text-heritage-terracotta border border-sandstone-300 hover:underline"
                      >
                        {cit.source_title} <ExternalLink className="w-2.5 h-2.5" />
                      </a>
                    ))}
                  </div>
                </div>
              )}
            </div>
          </div>
        ))}

        {loading && (
          <div className="flex items-center gap-2 text-sm text-heritage-muted">
            <Loader2 className="w-4 h-4 animate-spin text-heritage-gold" />
            Retrieving verified heritage records...
          </div>
        )}
      </div>

      {/* Input Form */}
      <form onSubmit={handleSubmit} className="flex gap-2">
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Ask about any Indian city, monument, IKS engineering, hidden gems, or a 4-hour plan..."
          className="flex-1 rounded-xl border border-sandstone-300 bg-ivory-50 px-4 py-3 text-sm text-heritage-brown focus:border-heritage-gold focus:outline-none"
        />
        <button type="submit" disabled={loading || !input.trim()} className="heritage-btn-primary px-6">
          <Send className="w-4 h-4" /> Send
        </button>
      </form>
    </div>
  );
}
