import React, { createContext, useContext, useState } from 'react';
import { LANGUAGES, UI_TRANSLATIONS } from './translations';

const LanguageContext = createContext(null);

export function LanguageProvider({ children }) {
  const [language, setLanguage] = useState('en');
  const [isSpeaking, setIsSpeaking] = useState(false);

  const t = UI_TRANSLATIONS[language] || UI_TRANSLATIONS.en;
  const currentLangMeta = LANGUAGES.find((l) => l.code === language) || LANGUAGES[0];

  const speakText = (text) => {
    if (typeof window === 'undefined' || !('speechSynthesis' in window)) {
      return false;
    }
    window.speechSynthesis.cancel();
    const cleaned = String(text || '').replace(/[*#_`]/g, '');
    if (!cleaned.trim()) return false;

    const utterance = new SpeechSynthesisUtterance(cleaned);
    utterance.lang = currentLangMeta.speechCode;
    utterance.rate = 0.96;
    utterance.onstart = () => setIsSpeaking(true);
    utterance.onend = () => setIsSpeaking(false);
    utterance.onerror = () => setIsSpeaking(false);
    window.speechSynthesis.speak(utterance);
    return true;
  };

  const stopSpeaking = () => {
    if (typeof window !== 'undefined' && 'speechSynthesis' in window) {
      window.speechSynthesis.cancel();
    }
    setIsSpeaking(false);
  };

  return (
    <LanguageContext.Provider
      value={{
        language,
        setLanguage,
        t,
        languages: LANGUAGES,
        isSpeaking,
        speakText,
        stopSpeaking,
      }}
    >
      {children}
    </LanguageContext.Provider>
  );
}

export function useLanguage() {
  const ctx = useContext(LanguageContext);
  if (!ctx) {
    throw new Error('useLanguage must be used within LanguageProvider');
  }
  return ctx;
}
