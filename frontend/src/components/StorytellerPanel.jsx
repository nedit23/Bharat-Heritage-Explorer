import React, { useEffect, useState } from 'react';
import { Sparkles, Send, Volume2, VolumeX, ExternalLink, Loader2 } from 'lucide-react';
import { askAiStoryteller } from '../api/client';
import { useLanguage } from '../i18n/LanguageContext';
import SourceBadge from './SourceBadge';

export default function StorytellerPanel({ placeId, placeName }) {
  const { language, t, isSpeaking, speakText, stopSpeaking } = useLanguage();
  const [storyData, setStoryData] = useState(null);
  const [question, setQuestion] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const loadStory = async (customQuestion = null) => {
    setLoading(true);
    setError('');
    try {
      const data = await askAiStoryteller({
        place_id: placeId,
        question: customQuestion,
        lang: language,
      });
      setStoryData(data);
    } catch (err) {
      setError(err.response?.data?.error || 'Could not load AI storytelling summary.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    if (placeId) {
      loadStory();
    }
    return () => stopSpeaking();
  }, [placeId, language]);

  const handleAsk = (e) => {
    e.preventDefault();
    if (!question.trim()) return;
    loadStory(question.trim());
    setQuestion('');
  };

  const displayBody = storyData?.story || storyData?.answer || '';

  return (
    <section className="heritage-card p-6 bg-gradient-to-br from-ivory-50 to-sandstone-100/60">
      <div className="flex flex-wrap items-center justify-between gap-3 mb-4">
        <div className="flex items-center gap-2">
          <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-heritage-gold/20 text-heritage-brown">
            <Sparkles className="h-4 w-4 text-heritage-gold" />
          </div>
          <div>
            <h3 className="font-serif text-lg font-bold text-heritage-brown">
              AI Heritage Storyteller
            </h3>
            <p className="text-xs text-heritage-muted">
              Simple, source-grounded narrative for {placeName}
            </p>
          </div>
        </div>

        <div className="flex items-center gap-2">
          <SourceBadge type="ai" />
          {displayBody && (
            <button
              type="button"
              onClick={() => (isSpeaking ? stopSpeaking() : speakText(displayBody))}
              className="heritage-btn-secondary !py-1.5 !px-3 !text-xs"
            >
              {isSpeaking ? (
                <>
                  <VolumeX className="w-3.5 h-3.5" /> {t.stopAudio}
                </>
              ) : (
                <>
                  <Volume2 className="w-3.5 h-3.5" /> {t.listenAudio}
                </>
              )}
            </button>
          )}
        </div>
      </div>

      {loading ? (
        <div className="flex items-center gap-2 py-6 text-sm text-heritage-muted">
          <Loader2 className="w-4 h-4 animate-spin text-heritage-gold" />
          Generating grounded historical story...
        </div>
      ) : error ? (
        <p className="text-sm text-red-700 py-2">{error}</p>
      ) : (
        <div className="space-y-4">
          <div className="prose prose-sm max-w-none text-heritage-brown whitespace-pre-line leading-relaxed">
            {displayBody}
          </div>

          {storyData?.disclaimer && (
            <p className="text-xs text-heritage-muted italic border-l-2 border-heritage-gold pl-3">
              {storyData.disclaimer}
            </p>
          )}

          {storyData?.citations && storyData.citations.length > 0 && (
            <div className="pt-2 border-t border-sandstone-200">
              <p className="text-xs font-semibold text-heritage-brown mb-1.5">
                Referenced Verified Sources:
              </p>
              <div className="flex flex-wrap gap-2">
                {storyData.citations.map((cit, idx) => (
                  <a
                    key={idx}
                    href={cit.source_url}
                    target="_blank"
                    rel="noreferrer"
                    className="inline-flex items-center gap-1 rounded-md bg-ivory-50 border border-sandstone-300 px-2.5 py-1 text-xs text-heritage-brown hover:border-heritage-gold"
                  >
                    {cit.source_title} <ExternalLink className="w-3 h-3 text-heritage-gold" />
                  </a>
                ))}
              </div>
            </div>
          )}
        </div>
      )}

      <form onSubmit={handleAsk} className="mt-5 flex flex-col sm:flex-row gap-2">
        <input
          type="text"
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          placeholder={`Ask a question about ${placeName} (e.g., What techniques were used?)`}
          className="flex-1 rounded-lg border border-sandstone-300 bg-ivory-50 px-3.5 py-2 text-sm text-heritage-brown placeholder:text-heritage-muted/70 focus:border-heritage-gold focus:outline-none"
        />
        <button type="submit" disabled={loading || !question.trim()} className="heritage-btn-primary">
          <Send className="w-4 h-4" /> Ask Storyteller
        </button>
      </form>
    </section>
  );
}
