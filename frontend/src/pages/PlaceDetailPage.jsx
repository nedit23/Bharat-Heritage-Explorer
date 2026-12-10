import React, { useEffect, useState } from 'react';
import { Link, useParams } from 'react-router-dom';
import {
  ArrowLeft,
  BookOpen,
  Clock,
  Compass,
  ExternalLink,
  Landmark,
  MapPin,
  Volume2,
  VolumeX,
} from 'lucide-react';
import { fetchNearbyPlaces, fetchPlaceDetail } from '../api/client';
import { useLanguage } from '../i18n/LanguageContext';
import FallbackImage from '../components/FallbackImage';
import LoadingState from '../components/LoadingState';
import SourceBadge from '../components/SourceBadge';
import StorytellerPanel from '../components/StorytellerPanel';
import PlaceCard from '../components/PlaceCard';

export default function PlaceDetailPage() {
  const { slug } = useParams();
  const { language, t, isSpeaking, speakText, stopSpeaking } = useLanguage();
  const [place, setPlace] = useState(null);
  const [nearby, setNearby] = useState([]);
  const [activeImageIdx, setActiveImageIdx] = useState(0);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    let active = true;
    setLoading(true);
    setError('');
    Promise.all([fetchPlaceDetail(slug, language), fetchNearbyPlaces(slug, 12, language)])
      .then(([placeData, nearbyData]) => {
        if (!active) return;
        setPlace(placeData);
        setNearby((nearbyData.nearby_places || []).slice(0, 3));
        setActiveImageIdx(0);
      })
      .catch((err) => {
        if (active) setError(err.response?.data?.error || 'Failed to load heritage record.');
      })
      .finally(() => {
        if (active) setLoading(false);
      });

    return () => {
      active = false;
      stopSpeaking();
    };
  }, [slug, language]);

  if (loading) return <LoadingState message="Loading historical record..." />;
  if (error || !place) {
    return (
      <div className="mx-auto max-w-4xl px-4 py-16 text-center space-y-4">
        <p className="text-heritage-terracotta font-medium">{error || 'Place not found.'}</p>
        <Link to="/cities" className="heritage-btn-secondary">
          <ArrowLeft className="w-4 h-4" /> Back to Explore Cities
        </Link>
      </div>
    );
  }

  const images = place.images && place.images.length > 0 ? place.images : [{ image_url: place.primary_image_url, caption: place.name }];
  const currentImg = images[activeImageIdx] || images[0];

  const handleReadOverview = () => {
    const narration = `${place.name}. ${place.short_summary} ${place.historical_background} ${place.architectural_significance}`;
    if (isSpeaking) stopSpeaking();
    else speakText(narration);
  };

  return (
    <div className="mx-auto max-w-6xl px-4 py-8 sm:px-6 lg:px-8 space-y-10">
      <div className="flex flex-wrap items-center justify-between gap-3">
        <Link to="/cities" className="inline-flex items-center gap-1.5 text-sm font-medium text-heritage-muted hover:text-heritage-brown">
          <ArrowLeft className="w-4 h-4" /> Back to {place.city_name || 'Explore Cities'}
        </Link>
        <div className="flex items-center gap-2">
          <SourceBadge type={place.verification_status} />
          <button type="button" onClick={handleReadOverview} className="heritage-btn-secondary !py-1.5 !px-3 !text-xs">
            {isSpeaking ? <VolumeX className="w-3.5 h-3.5" /> : <Volume2 className="w-3.5 h-3.5" />}
            {isSpeaking ? t.stopAudio : t.listenAudio}
          </button>
        </div>
      </div>

      {/* Hero Gallery + Key Metadata */}
      <div className="grid gap-8 lg:grid-cols-12">
        <div className="lg:col-span-7 space-y-3">
          <div className="h-80 sm:h-96 overflow-hidden rounded-xl border border-sandstone-300 bg-sandstone-200">
            <FallbackImage
              src={currentImg?.image_url}
              alt={currentImg?.caption || place.name}
              className="w-full h-full object-cover"
            />
          </div>
          {currentImg?.caption && (
            <p className="text-xs text-heritage-muted">
              {currentImg.caption} {currentImg.attribution ? `(${currentImg.attribution})` : ''}
            </p>
          )}
          {images.length > 1 && (
            <div className="flex gap-2 overflow-x-auto pb-1">
              {images.map((img, idx) => (
                <button
                  key={idx}
                  type="button"
                  onClick={() => setActiveImageIdx(idx)}
                  className={`h-16 w-24 shrink-0 overflow-hidden rounded-lg border-2 ${
                    idx === activeImageIdx ? 'border-heritage-gold' : 'border-sandstone-300'
                  }`}
                >
                  <FallbackImage src={img.image_url} alt={img.caption} className="w-full h-full object-cover" />
                </button>
              ))}
            </div>
          )}
        </div>

        <div className="lg:col-span-5 heritage-card p-6 space-y-4">
          <span className="inline-block rounded-full bg-sandstone-200 px-3 py-0.5 text-xs font-semibold text-heritage-brown">
            {place.category_name}
          </span>
          <h1 className="font-serif text-2xl sm:text-3xl font-bold text-heritage-dark">{place.name}</h1>
          {place.english_name && place.english_name !== place.name && (
            <p className="text-xs text-heritage-muted">{place.english_name}</p>
          )}
          <p className="text-sm text-heritage-brown leading-relaxed">{place.short_summary}</p>

          <dl className="space-y-2.5 border-t border-sandstone-200 pt-4 text-sm">
            <div>
              <dt className="text-xs font-semibold uppercase tracking-wider text-heritage-muted">Historical Period</dt>
              <dd className="text-heritage-brown">{place.historical_period || 'Documented heritage era'}</dd>
            </div>
            <div>
              <dt className="text-xs font-semibold uppercase tracking-wider text-heritage-muted">Dynasty / Patronage</dt>
              <dd className="text-heritage-brown">{place.dynasty_or_patron || 'Regional patronage'}</dd>
            </div>
            <div>
              <dt className="text-xs font-semibold uppercase tracking-wider text-heritage-muted">Location &amp; Coordinates</dt>
              <dd className="text-heritage-brown flex items-start gap-1.5">
                <MapPin className="w-4 h-4 text-heritage-gold shrink-0 mt-0.5" />
                <span>{place.address} ({place.latitude.toFixed(4)}, {place.longitude.toFixed(4)})</span>
              </dd>
            </div>
            <div>
              <dt className="text-xs font-semibold uppercase tracking-wider text-heritage-muted">Suggested Visit Duration</dt>
              <dd className="text-heritage-brown flex items-center gap-1.5">
                <Clock className="w-4 h-4 text-heritage-gold" /> ~{place.suggested_duration_mins} mins (estimate)
              </dd>
            </div>
            <div>
              <dt className="text-xs font-semibold uppercase tracking-wider text-heritage-muted">Visiting Notes</dt>
              <dd className="text-xs text-heritage-muted">
                {place.documented_timings || place.entry_notes || 'Opening hours not stored; check official portal locally.'}
              </dd>
            </div>
          </dl>

          <div className="pt-2 flex flex-wrap gap-2">
            <a
              href={`https://www.openstreetmap.org/directions?to=${place.latitude}%2C${place.longitude}`}
              target="_blank"
              rel="noreferrer"
              className="heritage-btn-secondary !text-xs"
            >
              Navigate (OSM) <ExternalLink className="w-3.5 h-3.5" />
            </a>
            <Link to="/itinerary" className="heritage-btn-primary !text-xs">
              Add to Itinerary Planner
            </Link>
          </div>
        </div>
      </div>

      {/* Structured Historical & Architectural Narrative */}
      <div className="grid gap-6 md:grid-cols-2">
        <div className="heritage-card p-6 space-y-2">
          <h2 className="font-serif text-xl font-bold text-heritage-brown flex items-center gap-2">
            <BookOpen className="w-5 h-5 text-heritage-gold" /> Historical Background
          </h2>
          <p className="text-sm text-heritage-brown leading-relaxed">{place.historical_background}</p>
        </div>

        <div className="heritage-card p-6 space-y-2">
          <h2 className="font-serif text-xl font-bold text-heritage-brown flex items-center gap-2">
            <Landmark className="w-5 h-5 text-heritage-gold" /> Architectural Significance
          </h2>
          <p className="text-sm text-heritage-brown leading-relaxed">{place.architectural_significance}</p>
        </div>

        <div className="heritage-card p-6 space-y-2">
          <h2 className="font-serif text-xl font-bold text-heritage-brown">Original Purpose &amp; Historical Use</h2>
          <p className="text-sm text-heritage-brown leading-relaxed">{place.original_purpose}</p>
        </div>

        <div className="heritage-card p-6 space-y-2">
          <h2 className="font-serif text-xl font-bold text-heritage-brown">Cultural Importance</h2>
          <p className="text-sm text-heritage-brown leading-relaxed">{place.cultural_importance}</p>
        </div>
      </div>

      {/* AI Storyteller */}
      <StorytellerPanel placeId={place.id} placeName={place.name} />

      {/* IKS Connections */}
      <section className="space-y-4">
        <div className="flex items-center justify-between">
          <h2 className="font-serif text-2xl font-bold text-heritage-brown flex items-center gap-2">
            <Compass className="w-6 h-6 text-heritage-gold" /> Indian Knowledge Systems (IKS) Connections
          </h2>
          <Link to="/iks" className="text-sm font-semibold text-heritage-brown hover:text-heritage-gold">
            Explore IKS Hub
          </Link>
        </div>

        {place.iks_connections && place.iks_connections.length > 0 ? (
          <div className="grid gap-4 md:grid-cols-2">
            {place.iks_connections.map((iks) => (
              <div key={iks.id} className="heritage-card p-5 space-y-2">
                <span className="inline-block rounded-md bg-heritage-gold/15 px-2.5 py-0.5 text-xs font-semibold text-heritage-brown">
                  {iks.iks_category_name}
                </span>
                <h3 className="font-serif text-lg font-bold text-heritage-brown">{iks.connection_title}</h3>
                <p className="text-sm text-heritage-brown leading-relaxed">{iks.explanation}</p>
                <p className="text-xs text-heritage-muted">
                  <strong>Historical Context:</strong> {iks.historical_context}
                </p>
                <a
                  href={iks.reference_url}
                  target="_blank"
                  rel="noreferrer"
                  className="inline-flex items-center gap-1 text-xs font-medium text-heritage-terracotta hover:underline"
                >
                  Ref: {iks.supporting_reference} <ExternalLink className="w-3 h-3" />
                </a>
              </div>
            ))}
          </div>
        ) : (
          <p className="text-sm text-heritage-muted">No IKS connections mapped yet for this location.</p>
        )}
      </section>

      {/* Verified Sources */}
      <section className="heritage-card p-6 space-y-3">
        <div className="flex items-center justify-between">
          <h2 className="font-serif text-xl font-bold text-heritage-brown">Verified References &amp; Sources</h2>
          <SourceBadge type="verified" />
        </div>
        <div className="grid gap-3 sm:grid-cols-2">
          {(place.sources || []).map((src) => (
            <a
              key={src.id}
              href={src.source_url}
              target="_blank"
              rel="noreferrer"
              className="flex items-start justify-between gap-3 rounded-lg border border-sandstone-300 bg-ivory-100 p-3.5 hover:border-heritage-gold transition-colors"
            >
              <div>
                <div className="text-sm font-semibold text-heritage-brown">{src.title}</div>
                <div className="text-xs text-heritage-muted">{src.publisher}</div>
                {src.accessed_note && <div className="text-[11px] text-heritage-muted mt-0.5">{src.accessed_note}</div>}
              </div>
              <ExternalLink className="w-4 h-4 text-heritage-gold shrink-0 mt-0.5" />
            </a>
          ))}
        </div>
      </section>

      {/* Nearby Heritage Attractions */}
      {nearby.length > 0 && (
        <section className="space-y-4">
          <h2 className="font-serif text-2xl font-bold text-heritage-brown">Nearby Heritage Attractions</h2>
          <div className="grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
            {nearby.map((np) => (
              <PlaceCard key={np.id} place={np} />
            ))}
          </div>
        </section>
      )}
    </div>
  );
}
