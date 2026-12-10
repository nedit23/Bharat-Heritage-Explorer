import React from 'react';
import { BrowserRouter, Route, Routes } from 'react-router-dom';
import { LanguageProvider } from './i18n/LanguageContext';
import Navbar from './components/Navbar';
import Footer from './components/Footer';
import HomePage from './pages/HomePage';
import ExploreCitiesPage from './pages/ExploreCitiesPage';
import HeritageMapPage from './pages/HeritageMapPage';
import PlaceDetailPage from './pages/PlaceDetailPage';
import IksExplorerPage from './pages/IksExplorerPage';
import HiddenHeritagePage from './pages/HiddenHeritagePage';
import AiGuidePage from './pages/AiGuidePage';
import ItineraryPage from './pages/ItineraryPage';

export default function App() {
  return (
    <LanguageProvider>
      <BrowserRouter>
        <div className="min-h-screen flex flex-col bg-ivory-100 text-heritage-brown">
          <Navbar />
          <main className="flex-1">
            <Routes>
              <Route path="/" element={<HomePage />} />
              <Route path="/cities" element={<ExploreCitiesPage />} />
              <Route path="/map" element={<HeritageMapPage />} />
              <Route path="/places/:slug" element={<PlaceDetailPage />} />
              <Route path="/iks" element={<IksExplorerPage />} />
              <Route path="/hidden-heritage" element={<HiddenHeritagePage />} />
              <Route path="/ai-guide" element={<AiGuidePage />} />
              <Route path="/itinerary" element={<ItineraryPage />} />
            </Routes>
          </main>
          <Footer />
        </div>
      </BrowserRouter>
    </LanguageProvider>
  );
}
