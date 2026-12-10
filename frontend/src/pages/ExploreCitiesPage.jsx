import React, { useEffect, useState } from 'react';
import { useSearchParams } from 'react-router-dom';
import { Search, PlusCircle, MapPin, Filter, X } from 'lucide-react';
import { createCity, fetchCategories, fetchCities, fetchPlaces } from '../api/client';
import { useLanguage } from '../i18n/LanguageContext';
import PlaceCard from '../components/PlaceCard';
import LoadingState from '../components/LoadingState';

export default function ExploreCitiesPage() {
  const { language } = useLanguage();
  const [searchParams, setSearchParams] = useSearchParams();
  const initialCity = searchParams.get('city') || 'mysuru';

  const [cities, setCities] = useState([]);
  const [selectedCitySlug, setSelectedCitySlug] = useState(initialCity);
  const [selectedState, setSelectedState] = useState('');
  const [categories, setCategories] = useState([]);
  const [places, setPlaces] = useState([]);
  const [citySearch, setCitySearch] = useState('');
  const [placeSearch, setPlaceSearch] = useState('');
  const [selectedCategory, setSelectedCategory] = useState('');
  const [visibilityFilter, setVisibilityFilter] = useState('all');
  const [loading, setLoading] = useState(true);

  const [showAddCity, setShowAddCity] = useState(false);
  const [cityForm, setCityForm] = useState({
    name: '',
    state: '',
    latitude: '',
    longitude: '',
    tagline: '',
    description: '',
    best_season: '',
  });
  const [cityStatusMsg, setCityStatusMsg] = useState('');

  const loadCitiesAndCategories = async (q = '') => {
    const [cityData, catData] = await Promise.all([fetchCities(q), fetchCategories()]);
    setCities(cityData);
    setCategories(catData);
    if (cityData.length > 0 && !cityData.some((c) => c.slug === selectedCitySlug)) {
      setSelectedCitySlug(cityData[0].slug);
    }
  };

  useEffect(() => {
    loadCitiesAndCategories();
  }, []);

  useEffect(() => {
    const urlCity = searchParams.get('city');
    if (urlCity && urlCity !== selectedCitySlug) {
      setSelectedCitySlug(urlCity);
    }
  }, [searchParams]);

  useEffect(() => {
    let active = true;
    setLoading(true);
    const params = { city: selectedCitySlug, lang: language };
    if (selectedCategory) params.category = selectedCategory;
    if (placeSearch.trim()) params.q = placeSearch.trim();
    if (visibilityFilter === 'popular') params.popular = true;
    if (visibilityFilter === 'hidden') params.hidden_gem = true;

    fetchPlaces(params)
      .then((data) => {
        if (active) setPlaces(data);
      })
      .finally(() => {
        if (active) setLoading(false);
      });

    return () => {
      active = false;
    };
  }, [selectedCitySlug, selectedCategory, placeSearch, visibilityFilter, language]);

  const statesList = Array.from(new Set(cities.map((c) => c.state))).sort();
  const visibleCities = selectedState
    ? cities.filter((c) => c.state === selectedState)
    : cities;

  const activeCity = cities.find((c) => c.slug === selectedCitySlug);

  const handleSelectCity = (slug) => {
    setSelectedCitySlug(slug);
    setSearchParams({ city: slug });
  };

  const handleCitySearch = async (e) => {
    e.preventDefault();
    await loadCitiesAndCategories(citySearch);
  };

  const handleAddCity = async (e) => {
    e.preventDefault();
    setCityStatusMsg('');
    try {
      const res = await createCity(cityForm);
      setCityStatusMsg(`Added ${res.city.name} (${res.city.state}). You can now attach heritage sites to it.`);
      setShowAddCity(false);
      setCityForm({ name: '', state: '', latitude: '', longitude: '', tagline: '', description: '', best_season: '' });
      await loadCitiesAndCategories();
      handleSelectCity(res.city.slug);
    } catch (err) {
      setCityStatusMsg(err.response?.data?.error || 'Could not add city.');
    }
  };

  return (
    <div className="mx-auto max-w-7xl px-4 py-10 sm:px-6 lg:px-8 space-y-8">
      <div className="flex flex-col md:flex-row md:items-end justify-between gap-4">
        <div>
          <h1 className="font-serif text-3xl font-bold text-heritage-brown">Explore Indian Cities</h1>
          <p className="text-sm text-heritage-muted mt-1">
            Browse {cities.length} cities across Indian states and union territories, filter monuments by category, and discover hidden gems.
          </p>
        </div>
        <button type="button" onClick={() => setShowAddCity((s) => !s)} className="heritage-btn-secondary">
          <PlusCircle className="w-4 h-4 text-heritage-gold" /> Add City (Extensible)
        </button>
      </div>

      {cityStatusMsg && (
        <div className="rounded-lg border border-heritage-gold/40 bg-sandstone-100 px-4 py-3 text-sm text-heritage-brown">
          {cityStatusMsg}
        </div>
      )}

      {showAddCity && (
        <form onSubmit={handleAddCity} className="heritage-card p-6 space-y-4">
          <div className="flex items-center justify-between">
            <h2 className="font-serif text-lg font-bold text-heritage-brown">
              Register an Additional Indian Heritage City
            </h2>
            <button type="button" onClick={() => setShowAddCity(false)} className="text-heritage-muted hover:text-heritage-brown">
              <X className="w-5 h-5" />
            </button>
          </div>
          <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
            <input
              required
              placeholder="City Name (e.g., Thanjavur)"
              value={cityForm.name}
              onChange={(e) => setCityForm({ ...cityForm, name: e.target.value })}
              className="rounded-lg border border-sandstone-300 bg-ivory-100 px-3 py-2 text-sm"
            />
            <input
              required
              placeholder="State (e.g., Tamil Nadu)"
              value={cityForm.state}
              onChange={(e) => setCityForm({ ...cityForm, state: e.target.value })}
              className="rounded-lg border border-sandstone-300 bg-ivory-100 px-3 py-2 text-sm"
            />
            <input
              placeholder="Best Season (optional)"
              value={cityForm.best_season}
              onChange={(e) => setCityForm({ ...cityForm, best_season: e.target.value })}
              className="rounded-lg border border-sandstone-300 bg-ivory-100 px-3 py-2 text-sm"
            />
            <input
              required
              type="number"
              step="any"
              placeholder="Latitude"
              value={cityForm.latitude}
              onChange={(e) => setCityForm({ ...cityForm, latitude: e.target.value })}
              className="rounded-lg border border-sandstone-300 bg-ivory-100 px-3 py-2 text-sm"
            />
            <input
              required
              type="number"
              step="any"
              placeholder="Longitude"
              value={cityForm.longitude}
              onChange={(e) => setCityForm({ ...cityForm, longitude: e.target.value })}
              className="rounded-lg border border-sandstone-300 bg-ivory-100 px-3 py-2 text-sm"
            />
            <input
              required
              placeholder="Short Tagline"
              value={cityForm.tagline}
              onChange={(e) => setCityForm({ ...cityForm, tagline: e.target.value })}
              className="rounded-lg border border-sandstone-300 bg-ivory-100 px-3 py-2 text-sm"
            />
          </div>
          <textarea
            required
            rows={2}
            placeholder="City historical overview..."
            value={cityForm.description}
            onChange={(e) => setCityForm({ ...cityForm, description: e.target.value })}
            className="w-full rounded-lg border border-sandstone-300 bg-ivory-100 px-3 py-2 text-sm"
          />
          <button type="submit" className="heritage-btn-primary">
            Save City to Database
          </button>
        </form>
      )}

      {/* City & State Filter Card */}
      <div className="heritage-card p-5 space-y-4">
        <div className="flex flex-col md:flex-row gap-3">
          <form onSubmit={handleCitySearch} className="flex flex-1 gap-2">
            <div className="relative flex-1">
              <Search className="w-4 h-4 text-heritage-muted absolute left-3 top-3" />
              <input
                type="text"
                value={citySearch}
                onChange={(e) => setCitySearch(e.target.value)}
                placeholder="Search Indian cities by name, state, or theme..."
                className="w-full rounded-lg border border-sandstone-300 bg-ivory-100 pl-9 pr-3 py-2 text-sm focus:border-heritage-gold focus:outline-none"
              />
            </div>
            <button type="submit" className="heritage-btn-secondary">
              Search
            </button>
          </form>

          <select
            value={selectedState}
            onChange={(e) => {
              const st = e.target.value;
              setSelectedState(st);
              if (st) {
                const match = cities.find((c) => c.state === st);
                if (match) handleSelectCity(match.slug);
              }
            }}
            className="rounded-lg border border-sandstone-300 bg-ivory-100 px-3 py-2 text-sm text-heritage-brown"
          >
            <option value="">All States &amp; UTs ({statesList.length})</option>
            {statesList.map((st) => (
              <option key={st} value={st}>
                {st}
              </option>
            ))}
          </select>
        </div>

        <div className="flex flex-wrap gap-2 max-h-44 overflow-y-auto pr-1">
          {visibleCities.map((c) => (
            <button
              key={c.id}
              type="button"
              onClick={() => handleSelectCity(c.slug)}
              className={`inline-flex items-center gap-1.5 rounded-lg px-3 py-1.5 text-xs font-medium border transition-colors ${
                selectedCitySlug === c.slug
                  ? 'bg-heritage-brown text-ivory-50 border-heritage-brown'
                  : 'bg-ivory-100 text-heritage-brown border-sandstone-300 hover:bg-sandstone-100'
              }`}
            >
              <MapPin className="w-3 h-3 shrink-0" />
              <span>{c.name}</span>
              <span className="opacity-75">({c.state})</span>
              <span className="rounded-full bg-heritage-gold/25 px-1.5 py-0.5 text-[10px]">
                {c.place_count ?? 0}
              </span>
            </button>
          ))}
        </div>

        {activeCity && (
          <div className="border-t border-sandstone-200 pt-4">
            <div className="flex flex-wrap items-baseline justify-between gap-2">
              <h2 className="font-serif text-xl font-bold text-heritage-brown">
                {activeCity.name}, {activeCity.state} — {activeCity.tagline}
              </h2>
              {activeCity.best_season && (
                <span className="text-xs font-medium text-heritage-terracotta">
                  Best Season: {activeCity.best_season}
                </span>
              )}
            </div>
            <p className="text-sm text-heritage-muted mt-1.5 leading-relaxed">{activeCity.description}</p>
          </div>
        )}
      </div>

      {/* Heritage Place Search & Category Filters */}
      <div className="space-y-4">
        <div className="flex flex-col lg:flex-row gap-3 items-stretch lg:items-center justify-between">
          <div className="relative flex-1 max-w-md">
            <Search className="w-4 h-4 text-heritage-muted absolute left-3 top-3" />
            <input
              type="text"
              value={placeSearch}
              onChange={(e) => setPlaceSearch(e.target.value)}
              placeholder="Search monuments, dynasties, temples, crafts..."
              className="w-full rounded-lg border border-sandstone-300 bg-ivory-50 pl-9 pr-3 py-2 text-sm focus:border-heritage-gold focus:outline-none"
            />
          </div>

          <div className="flex flex-wrap items-center gap-2">
            <Filter className="w-4 h-4 text-heritage-muted" />
            {[
              { id: 'all', label: 'All Sites' },
              { id: 'popular', label: 'Popular' },
              { id: 'hidden', label: 'Lesser-Known' },
            ].map((opt) => (
              <button
                key={opt.id}
                type="button"
                onClick={() => setVisibilityFilter(opt.id)}
                className={`rounded-full px-3 py-1 text-xs font-medium border ${
                  visibilityFilter === opt.id
                    ? 'bg-heritage-gold text-ivory-50 border-heritage-gold'
                    : 'bg-ivory-50 text-heritage-brown border-sandstone-300 hover:bg-sandstone-100'
                }`}
              >
                {opt.label}
              </button>
            ))}
          </div>
        </div>

        <div className="flex flex-wrap gap-2">
          <button
            type="button"
            onClick={() => setSelectedCategory('')}
            className={`rounded-lg px-3 py-1.5 text-xs font-medium border ${
              selectedCategory === ''
                ? 'bg-heritage-brown text-ivory-50 border-heritage-brown'
                : 'bg-ivory-50 text-heritage-brown border-sandstone-300 hover:bg-sandstone-100'
            }`}
          >
            All Categories
          </button>
          {categories.map((cat) => (
            <button
              key={cat.id}
              type="button"
              onClick={() => setSelectedCategory(cat.slug)}
              className={`rounded-lg px-3 py-1.5 text-xs font-medium border ${
                selectedCategory === cat.slug
                  ? 'bg-heritage-brown text-ivory-50 border-heritage-brown'
                  : 'bg-ivory-50 text-heritage-brown border-sandstone-300 hover:bg-sandstone-100'
              }`}
            >
              {cat.name}
            </button>
          ))}
        </div>
      </div>

      {loading ? (
        <LoadingState />
      ) : places.length === 0 ? (
        <div className="heritage-card p-10 text-center text-heritage-muted">
          No heritage locations matched your filters in {activeCity?.name || 'this city'}.
        </div>
      ) : (
        <div className="grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
          {places.map((place) => (
            <PlaceCard key={place.id} place={place} />
          ))}
        </div>
      )}
    </div>
  );
}
