import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { Compass, ExternalLink, MapPin, Navigation, SlidersHorizontal } from 'lucide-react';
import { fetchCategories, fetchCities, fetchPlaces } from '../api/client';
import { useLanguage } from '../i18n/LanguageContext';
import HeritageLeafletMap from '../components/HeritageLeafletMap';
import FallbackImage from '../components/FallbackImage';
import SourceBadge from '../components/SourceBadge';
import LoadingState from '../components/LoadingState';

export default function HeritageMapPage() {
  const { language } = useLanguage();
  const [cities, setCities] = useState([]);
  const [selectedCitySlug, setSelectedCitySlug] = useState('mysuru');
  const [places, setPlaces] = useState([]);
  const [categories, setCategories] = useState([]);
  const [selectedCategory, setSelectedCategory] = useState('');
  const [hiddenOnly, setHiddenOnly] = useState(false);
  const [useRadiusFilter, setUseRadiusFilter] = useState(false);
  const [radiusKm, setRadiusKm] = useState(25);
  const [refPoint, setRefPoint] = useState({ lat: 12.2958, lng: 76.6394, label: 'Mysuru Center' });
  const [selectedPlace, setSelectedPlace] = useState(null);
  const [loading, setLoading] = useState(true);
  const [geoMsg, setGeoMsg] = useState('');

  useEffect(() => {
    Promise.all([fetchCities(), fetchCategories()])
      .then(([cityData, catData]) => {
        setCities(cityData);
        setCategories(catData);
      })
      .catch(() => {});
  }, []);

  const handleCityChange = (slug) => {
    setSelectedCitySlug(slug);
    if (slug === 'all') {
      setUseRadiusFilter(false);
      setRefPoint({ lat: 22.5, lng: 79.0, label: 'India Center' });
      return;
    }
    const found = cities.find((c) => c.slug === slug);
    if (found) {
      setRefPoint({ lat: Number(found.latitude), lng: Number(found.longitude), label: `${found.name} Center` });
    }
  };

  useEffect(() => {
    let active = true;
    setLoading(true);
    const params = {
      lang: language,
      lat: refPoint.lat,
      lng: refPoint.lng,
    };
    if (selectedCitySlug && selectedCitySlug !== 'all') {
      params.city = selectedCitySlug;
    }
    if (useRadiusFilter) params.radius_km = radiusKm;
    if (selectedCategory) params.category = selectedCategory;
    if (hiddenOnly) params.hidden_gem = true;

    fetchPlaces(params)
      .then((data) => {
        if (!active) return;
        setPlaces(data);
        if (data.length > 0 && (!selectedPlace || !data.some((p) => p.id === selectedPlace.id))) {
          setSelectedPlace(data[0]);
        } else if (data.length === 0) {
          setSelectedPlace(null);
        }
      })
      .finally(() => {
        if (active) setLoading(false);
      });

    return () => {
      active = false;
    };
  }, [selectedCitySlug, selectedCategory, hiddenOnly, useRadiusFilter, radiusKm, refPoint, language]);

  const handleUseMyLocation = () => {
    if (!navigator.geolocation) {
      setGeoMsg('Geolocation is not supported in this browser.');
      return;
    }
    setGeoMsg('Requesting current position...');
    navigator.geolocation.getCurrentPosition(
      (pos) => {
        setSelectedCitySlug('all');
        setRefPoint({
          lat: pos.coords.latitude,
          lng: pos.coords.longitude,
          label: 'Your Current Location',
        });
        setUseRadiusFilter(false);
        setGeoMsg('Distances centered on your coordinates across India.');
      },
      () => {
        setGeoMsg('Could not access device location; using selected city center.');
      }
    );
  };

  return (
    <div className="mx-auto max-w-7xl px-4 py-8 sm:px-6 lg:px-8 space-y-6">
      <div className="flex flex-col md:flex-row md:items-end justify-between gap-4">
        <div>
          <h1 className="font-serif text-3xl font-bold text-heritage-brown">Interactive Heritage Map</h1>
          <p className="text-sm text-heritage-muted mt-1">
            Explore heritage coordinates across all Indian states via OpenStreetMap with distance and category filters.
          </p>
        </div>
        <div className="flex flex-wrap gap-2">
          <button type="button" onClick={handleUseMyLocation} className="heritage-btn-secondary !text-xs">
            <Navigation className="w-3.5 h-3.5 text-heritage-gold" /> Use My Coordinates
          </button>
          <button
            type="button"
            onClick={() => handleCityChange('mysuru')}
            className="heritage-btn-secondary !text-xs"
          >
            <MapPin className="w-3.5 h-3.5" /> Reset to Mysuru
          </button>
        </div>
      </div>

      {geoMsg && <p className="text-xs text-heritage-terracotta font-medium">{geoMsg}</p>}

      {/* Map Filters Bar */}
      <div className="heritage-card p-4 flex flex-wrap items-center gap-4">
        <div className="flex items-center gap-2">
          <MapPin className="w-4 h-4 text-heritage-gold" />
          <select
            aria-label="Select City on Map"
            value={selectedCitySlug}
            onChange={(e) => handleCityChange(e.target.value)}
            className="rounded-lg border border-sandstone-300 bg-ivory-100 px-3 py-1.5 text-xs font-medium text-heritage-brown"
          >
            <option value="all">All India ({cities.length} Cities)</option>
            {cities.map((c) => (
              <option key={c.id} value={c.slug}>
                {c.name} ({c.state})
              </option>
            ))}
          </select>
        </div>

        <div className="flex items-center gap-2">
          <SlidersHorizontal className="w-4 h-4 text-heritage-gold" />
          <select
            value={selectedCategory}
            onChange={(e) => setSelectedCategory(e.target.value)}
            className="rounded-lg border border-sandstone-300 bg-ivory-100 px-3 py-1.5 text-xs font-medium text-heritage-brown"
          >
            <option value="">All Categories</option>
            {categories.map((cat) => (
              <option key={cat.id} value={cat.slug}>
                {cat.name}
              </option>
            ))}
          </select>
        </div>

        <label className="inline-flex items-center gap-2 text-xs font-medium text-heritage-brown cursor-pointer">
          <input
            type="checkbox"
            checked={hiddenOnly}
            onChange={(e) => setHiddenOnly(e.target.checked)}
            className="rounded border-sandstone-400 text-heritage-brown"
          />
          Hidden Heritage Only
        </label>

        <label className="inline-flex items-center gap-2 text-xs font-medium text-heritage-brown cursor-pointer">
          <input
            type="checkbox"
            checked={useRadiusFilter}
            onChange={(e) => setUseRadiusFilter(e.target.checked)}
            className="rounded border-sandstone-400 text-heritage-brown"
          />
          Radius ({radiusKm} km around {refPoint.label})
        </label>

        {useRadiusFilter && (
          <input
            type="range"
            min="2"
            max="100"
            step="1"
            value={radiusKm}
            onChange={(e) => setRadiusKm(Number(e.target.value))}
            className="w-32 accent-heritage-brown"
          />
        )}

        <div className="ml-auto flex items-center gap-3 text-xs text-heritage-muted">
          <span className="inline-flex items-center gap-1">
            <span className="h-2.5 w-2.5 rounded-full bg-heritage-brown inline-block" /> Popular
          </span>
          <span className="inline-flex items-center gap-1">
            <span className="h-2.5 w-2.5 rounded-full bg-heritage-gold inline-block" /> Hidden Gem
          </span>
          <span className="inline-flex items-center gap-1">
            <span className="h-2.5 w-2.5 rounded-full bg-heritage-terracotta inline-block" /> Selected
          </span>
        </div>
      </div>

      {loading ? (
        <LoadingState message="Loading interactive map markers..." />
      ) : (
        <div className="grid gap-6 lg:grid-cols-12">
          <div className="lg:col-span-8">
            <HeritageLeafletMap
              places={places}
              center={[refPoint.lat, refPoint.lng]}
              radiusKm={useRadiusFilter ? radiusKm : null}
              selectedPlaceId={selectedPlace?.id}
              onSelectPlace={(p) => setSelectedPlace(p)}
              heightClass="h-[520px]"
            />
          </div>

          <div className="lg:col-span-4 space-y-4">
            {selectedPlace ? (
              <div className="heritage-card overflow-hidden">
                <div className="h-44 bg-sandstone-200">
                  <FallbackImage
                    src={selectedPlace.primary_image_url}
                    alt={selectedPlace.name}
                    className="w-full h-full object-cover"
                  />
                </div>
                <div className="p-5 space-y-3">
                  <div className="flex items-center justify-between gap-2">
                    <SourceBadge type={selectedPlace.verification_status} />
                    {selectedPlace.estimated_distance_km !== undefined && (
                      <span className="text-xs font-semibold text-heritage-terracotta">
                        ~{selectedPlace.estimated_distance_km} km est.
                      </span>
                    )}
                  </div>

                  <h2 className="font-serif text-xl font-bold text-heritage-brown">
                    {selectedPlace.name}
                  </h2>
                  <p className="text-xs text-heritage-muted">{selectedPlace.address}</p>
                  <p className="text-sm text-heritage-brown leading-relaxed">
                    {selectedPlace.short_summary}
                  </p>

                  {selectedPlace.iks_tags?.length > 0 && (
                    <div className="flex flex-wrap gap-1.5">
                      {selectedPlace.iks_tags.map((tag) => (
                        <span
                          key={tag.id}
                          className="inline-flex items-center gap-1 rounded-md bg-sandstone-100 px-2 py-0.5 text-[11px] text-heritage-brown"
                        >
                          <Compass className="w-3 h-3 text-heritage-gold" />
                          {tag.name}
                        </span>
                      ))}
                    </div>
                  )}

                  <div className="pt-2 flex flex-col gap-2">
                    <Link to={`/places/${selectedPlace.slug}`} className="heritage-btn-primary w-full">
                      Open Full Heritage Record &amp; AI Storyteller
                    </Link>
                    <div className="grid grid-cols-2 gap-2">
                      <a
                        href={`https://www.openstreetmap.org/directions?to=${selectedPlace.latitude}%2C${selectedPlace.longitude}`}
                        target="_blank"
                        rel="noreferrer"
                        className="heritage-btn-secondary !text-xs"
                      >
                        OSM Directions <ExternalLink className="w-3 h-3" />
                      </a>
                      <a
                        href={`https://www.google.com/maps/dir/?api=1&destination=${selectedPlace.latitude},${selectedPlace.longitude}`}
                        target="_blank"
                        rel="noreferrer"
                        className="heritage-btn-secondary !text-xs"
                      >
                        Google Maps <ExternalLink className="w-3 h-3" />
                      </a>
                    </div>
                  </div>
                </div>
              </div>
            ) : (
              <div className="heritage-card p-6 text-sm text-heritage-muted">
                No markers matched the active filter. Try disabling the radius filter or switching cities.
              </div>
            )}

            <div className="heritage-card p-4 max-h-56 overflow-y-auto space-y-2">
              <h3 className="text-xs font-bold uppercase tracking-wider text-heritage-muted">
                Visible Locations ({places.length})
              </h3>
              {places.map((p) => (
                <button
                  key={p.id}
                  type="button"
                  onClick={() => setSelectedPlace(p)}
                  className={`w-full text-left rounded-lg px-3 py-2 text-xs transition-colors flex items-center justify-between ${
                    selectedPlace?.id === p.id
                      ? 'bg-heritage-brown text-ivory-50'
                      : 'hover:bg-sandstone-100 text-heritage-brown'
                  }`}
                >
                  <span className="font-medium truncate pr-2">
                    {p.name} ({p.city_name})
                  </span>
                  <span className="shrink-0 opacity-80">~{p.estimated_distance_km} km</span>
                </button>
              ))}
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
