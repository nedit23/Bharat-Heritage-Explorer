import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import {
  ArrowDown,
  ArrowUp,
  CalendarClock,
  Info,
  Plus,
  Save,
  Sparkles,
  Trash2,
} from 'lucide-react';
import {
  deleteItinerary,
  fetchCities,
  fetchItineraries,
  fetchPlaces,
  generateItinerary,
  saveItinerary,
  updateItinerary,
} from '../api/client';
import HeritageLeafletMap from '../components/HeritageLeafletMap';
import LoadingState from '../components/LoadingState';

const INTEREST_OPTIONS = [
  { id: 'architecture', label: 'Architecture & Vastu' },
  { id: 'history', label: 'Royal & Regional History' },
  { id: 'engineering', label: 'Ancient & Water Engineering' },
  { id: 'temples', label: 'Temples & Sacred Sites' },
  { id: 'culture', label: 'Markets, Art & Culture' },
  { id: 'manuscripts', label: 'Manuscripts & Literature' },
];

export default function ItineraryPage() {
  const [cities, setCities] = useState([]);
  const [cityPlaces, setCityPlaces] = useState([]);
  const [savedItineraries, setSavedItineraries] = useState([]);

  const [citySlug, setCitySlug] = useState('mysuru');
  const [hours, setHours] = useState(4);
  const [interests, setInterests] = useState(['architecture', 'history', 'culture']);
  const [includeHidden, setIncludeHidden] = useState(true);

  const [draft, setDraft] = useState(null);
  const [editingId, setEditingId] = useState(null);
  const [addPlaceId, setAddPlaceId] = useState('');
  const [loading, setLoading] = useState(true);
  const [generating, setGenerating] = useState(false);
  const [statusMsg, setStatusMsg] = useState('');

  const loadInitial = async () => {
    setLoading(true);
    try {
      const [cityList, placeList, savedList] = await Promise.all([
        fetchCities(),
        fetchPlaces({ city: citySlug }),
        fetchItineraries(),
      ]);
      setCities(cityList);
      setCityPlaces(placeList);
      setSavedItineraries(savedList);
      if (placeList.length > 0) setAddPlaceId(String(placeList[0].id));
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadInitial();
  }, [citySlug]);

  const toggleInterest = (id) => {
    setInterests((prev) => (prev.includes(id) ? prev.filter((x) => x !== id) : [...prev, id]));
  };

  const handleGenerate = async () => {
    setGenerating(true);
    setStatusMsg('');
    setEditingId(null);
    try {
      const plan = await generateItinerary({
        city_slug: citySlug,
        available_hours: hours,
        interests,
        include_hidden_gems: includeHidden,
      });
      setDraft(plan);
    } catch (err) {
      setStatusMsg(err.response?.data?.error || 'Failed to generate itinerary.');
    } finally {
      setGenerating(false);
    }
  };

  const moveStop = (index, direction) => {
    if (!draft) return;
    const newStops = [...draft.stops];
    const targetIdx = index + direction;
    if (targetIdx < 0 || targetIdx >= newStops.length) return;
    [newStops[index], newStops[targetIdx]] = [newStops[targetIdx], newStops[index]];
    setDraft({
      ...draft,
      stops: newStops.map((s, idx) => ({ ...s, visit_order: idx + 1 })),
    });
  };

  const removeStop = (index) => {
    if (!draft || draft.stops.length <= 1) return;
    const newStops = draft.stops
      .filter((_, idx) => idx !== index)
      .map((s, idx) => ({ ...s, visit_order: idx + 1 }));
    setDraft({ ...draft, stops: newStops });
  };

  const addStop = () => {
    if (!draft || !addPlaceId) return;
    const placeObj = cityPlaces.find((p) => String(p.id) === String(addPlaceId));
    if (!placeObj) return;
    if (draft.stops.some((s) => s.place_id === placeObj.id)) {
      setStatusMsg(`${placeObj.name} is already in your itinerary.`);
      return;
    }
    const nextStop = {
      place_id: placeObj.id,
      visit_order: draft.stops.length + 1,
      estimated_duration_mins: placeObj.suggested_duration_mins || 60,
      distance_from_prev_km: 0,
      notes: 'Added manually.',
      place: placeObj,
    };
    setDraft({ ...draft, stops: [...draft.stops, nextStop] });
  };

  const handleSave = async () => {
    if (!draft || draft.stops.length === 0) return;
    setStatusMsg('');
    const payload = {
      city_slug: citySlug,
      title: draft.title,
      available_hours: draft.available_hours || hours,
      interests: draft.interests || interests,
      notes: draft.notes || 'Personalised heritage route. Distances and durations are estimates.',
      stops: draft.stops.map((s) => ({
        place_id: s.place_id,
        estimated_duration_mins: s.estimated_duration_mins,
        notes: s.notes || '',
      })),
    };

    try {
      let res;
      if (editingId) {
        res = await updateItinerary(editingId, payload);
        setStatusMsg('Saved itinerary updated in database.');
      } else {
        res = await saveItinerary(payload);
        setEditingId(res.itinerary.id);
        setStatusMsg('New itinerary saved to database.');
      }
      setDraft(res.itinerary);
      const list = await fetchItineraries();
      setSavedItineraries(list);
    } catch (err) {
      setStatusMsg(err.response?.data?.error || 'Failed to save itinerary.');
    }
  };

  const handleDelete = async (id) => {
    await deleteItinerary(id);
    if (editingId === id) {
      setEditingId(null);
      setDraft(null);
    }
    const list = await fetchItineraries();
    setSavedItineraries(list);
    setStatusMsg('Itinerary deleted.');
  };

  if (loading) return <LoadingState message="Loading itinerary planner..." />;

  const mapPlaces = (draft?.stops || []).map((s) => s.place).filter(Boolean);
  const routeCoords = mapPlaces.map((p) => [Number(p.latitude), Number(p.longitude)]);

  return (
    <div className="mx-auto max-w-7xl px-4 py-10 sm:px-6 lg:px-8 space-y-10">
      <div>
        <div className="inline-flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-heritage-gold mb-1">
          <CalendarClock className="w-4 h-4" /> Module 6 &bull; Route Builder
        </div>
        <h1 className="font-serif text-3xl font-bold text-heritage-brown">
          Personalised Heritage Itinerary
        </h1>
        <p className="text-sm text-heritage-muted mt-1 max-w-3xl">
          Choose your city, available hours, and interests to generate a geographically ordered route. Edit, reorder, and save your itinerary.
        </p>
      </div>

      {/* Generator Controls */}
      <div className="heritage-card p-6 space-y-5">
        <div className="grid gap-5 md:grid-cols-3">
          <div>
            <label className="block text-xs font-bold uppercase tracking-wider text-heritage-muted mb-1.5">
              Select City
            </label>
            <select
              value={citySlug}
              onChange={(e) => setCitySlug(e.target.value)}
              className="w-full rounded-lg border border-sandstone-300 bg-ivory-100 px-3 py-2 text-sm text-heritage-brown"
            >
              {cities.map((c) => (
                <option key={c.id} value={c.slug}>
                  {c.name}, {c.state}
                </option>
              ))}
            </select>
          </div>

          <div>
            <label className="block text-xs font-bold uppercase tracking-wider text-heritage-muted mb-1.5">
              Available Time: {hours} hours
            </label>
            <div className="flex items-center gap-2">
              {[2, 4, 6, 8].map((h) => (
                <button
                  key={h}
                  type="button"
                  onClick={() => setHours(h)}
                  className={`flex-1 rounded-lg border py-2 text-xs font-semibold ${
                    hours === h
                      ? 'bg-heritage-brown text-ivory-50 border-heritage-brown'
                      : 'bg-ivory-100 text-heritage-brown border-sandstone-300'
                  }`}
                >
                  {h} hrs
                </button>
              ))}
            </div>
          </div>

          <div className="flex items-end">
            <label className="inline-flex items-center gap-2 text-sm font-medium text-heritage-brown cursor-pointer pb-2">
              <input
                type="checkbox"
                checked={includeHidden}
                onChange={(e) => setIncludeHidden(e.target.checked)}
                className="rounded border-sandstone-400"
              />
              Include Lesser-Known Heritage Gems
            </label>
          </div>
        </div>

        <div>
          <label className="block text-xs font-bold uppercase tracking-wider text-heritage-muted mb-2">
            Interests
          </label>
          <div className="flex flex-wrap gap-2">
            {INTEREST_OPTIONS.map((opt) => (
              <button
                key={opt.id}
                type="button"
                onClick={() => toggleInterest(opt.id)}
                className={`rounded-full px-3.5 py-1.5 text-xs font-medium border transition-colors ${
                  interests.includes(opt.id)
                    ? 'bg-heritage-gold text-ivory-50 border-heritage-gold'
                    : 'bg-ivory-100 text-heritage-brown border-sandstone-300 hover:bg-sandstone-100'
                }`}
              >
                {opt.label}
              </button>
            ))}
          </div>
        </div>

        <button type="button" onClick={handleGenerate} disabled={generating} className="heritage-btn-primary">
          <Sparkles className="w-4 h-4" />
          {generating ? 'Generating Geographic Route...' : 'Generate Suggested Itinerary'}
        </button>
      </div>

      {statusMsg && (
        <div className="rounded-lg border border-heritage-gold/40 bg-sandstone-100 px-4 py-3 text-sm text-heritage-brown">
          {statusMsg}
        </div>
      )}

      {/* Active Draft Editor + Map */}
      {draft && (
        <div className="grid gap-6 lg:grid-cols-12">
          <div className="lg:col-span-7 heritage-card p-6 space-y-4">
            <div className="flex flex-wrap items-center justify-between gap-3">
              <input
                type="text"
                value={draft.title}
                onChange={(e) => setDraft({ ...draft, title: e.target.value })}
                className="flex-1 font-serif text-xl font-bold text-heritage-brown bg-ivory-100 border border-sandstone-300 rounded-lg px-3 py-1.5"
              />
              <button type="button" onClick={handleSave} className="heritage-btn-primary !py-2">
                <Save className="w-4 h-4" /> {editingId ? 'Update Saved' : 'Save Itinerary'}
              </button>
            </div>

            <div className="flex flex-wrap gap-4 text-xs text-heritage-muted bg-sandstone-100 rounded-lg p-3">
              <span>
                <strong>Stops:</strong> {draft.stops.length}
              </span>
              <span>
                <strong>Est. Route Distance:</strong> ~{draft.total_estimated_distance_km} km
              </span>
              <span>
                <strong>Est. Total Duration:</strong> ~{draft.total_estimated_duration_mins} mins
              </span>
            </div>

            <div className="flex items-start gap-2 rounded-lg border border-sandstone-300 bg-ivory-100 p-3 text-xs text-heritage-muted">
              <Info className="w-4 h-4 text-heritage-gold shrink-0 mt-0.5" />
              <span>
                {draft.estimates_disclaimer ||
                  'Distances are straight-line coordinate estimates and durations are suggested averages. Verify opening hours locally.'}
              </span>
            </div>

            <div className="space-y-3">
              {draft.stops.map((stop, idx) => (
                <div
                  key={stop.place_id}
                  className="rounded-xl border border-sandstone-300 bg-ivory-100 p-4 flex flex-col sm:flex-row sm:items-center justify-between gap-3"
                >
                  <div className="space-y-1">
                    <div className="flex items-center gap-2">
                      <span className="flex h-6 w-6 items-center justify-center rounded-full bg-heritage-brown text-xs font-bold text-ivory-50">
                        {idx + 1}
                      </span>
                      <Link
                        to={`/places/${stop.place?.slug}`}
                        className="font-serif font-bold text-heritage-brown hover:text-heritage-gold"
                      >
                        {stop.place?.name}
                      </Link>
                    </div>
                    <div className="text-xs text-heritage-muted pl-8">
                      Suggested visit: ~{stop.estimated_duration_mins} mins
                      {stop.distance_from_prev_km > 0 && (
                        <> &bull; ~{stop.distance_from_prev_km} km (est.) from previous stop</>
                      )}
                    </div>
                  </div>

                  <div className="flex items-center gap-1.5 pl-8 sm:pl-0">
                    <button
                      type="button"
                      onClick={() => moveStop(idx, -1)}
                      disabled={idx === 0}
                      className="rounded-md border border-sandstone-300 p-1.5 hover:bg-sandstone-100 disabled:opacity-40"
                      title="Move up"
                    >
                      <ArrowUp className="w-3.5 h-3.5" />
                    </button>
                    <button
                      type="button"
                      onClick={() => moveStop(idx, 1)}
                      disabled={idx === draft.stops.length - 1}
                      className="rounded-md border border-sandstone-300 p-1.5 hover:bg-sandstone-100 disabled:opacity-40"
                      title="Move down"
                    >
                      <ArrowDown className="w-3.5 h-3.5" />
                    </button>
                    <button
                      type="button"
                      onClick={() => removeStop(idx)}
                      disabled={draft.stops.length <= 1}
                      className="rounded-md border border-red-200 p-1.5 text-red-700 hover:bg-red-50 disabled:opacity-40"
                      title="Remove stop"
                    >
                      <Trash2 className="w-3.5 h-3.5" />
                    </button>
                  </div>
                </div>
              ))}
            </div>

            {/* Add another stop */}
            <div className="flex flex-col sm:flex-row gap-2 pt-2 border-t border-sandstone-200">
              <select
                value={addPlaceId}
                onChange={(e) => setAddPlaceId(e.target.value)}
                className="flex-1 rounded-lg border border-sandstone-300 bg-ivory-100 px-3 py-2 text-xs text-heritage-brown"
              >
                {cityPlaces.map((p) => (
                  <option key={p.id} value={p.id}>
                    {p.name} (~{p.suggested_duration_mins} mins)
                  </option>
                ))}
              </select>
              <button type="button" onClick={addStop} className="heritage-btn-secondary !text-xs">
                <Plus className="w-3.5 h-3.5" /> Add Stop
              </button>
            </div>
          </div>

          <div className="lg:col-span-5">
            <HeritageLeafletMap
              places={mapPlaces}
              routeCoordinates={routeCoords}
              heightClass="h-[480px]"
            />
          </div>
        </div>
      )}

      {/* Saved Itineraries */}
      <section className="space-y-4 pt-4 border-t border-sandstone-300">
        <h2 className="font-serif text-2xl font-bold text-heritage-brown">Saved Itineraries</h2>
        <div className="grid gap-4 md:grid-cols-2">
          {savedItineraries.map((it) => (
            <div key={it.id} className="heritage-card p-5 space-y-3">
              <div className="flex items-start justify-between gap-2">
                <div>
                  <h3 className="font-serif text-lg font-bold text-heritage-brown">{it.title}</h3>
                  <p className="text-xs text-heritage-muted">
                    {it.city_name} &bull; {it.available_hours} hrs &bull; {it.stops?.length || 0} stops &bull; ~
                    {it.total_estimated_distance_km} km est.
                  </p>
                </div>
                <div className="flex gap-2">
                  <button
                    type="button"
                    onClick={() => {
                      setDraft(it);
                      setEditingId(it.id);
                      window.scrollTo({ top: 0, behavior: 'smooth' });
                    }}
                    className="heritage-btn-secondary !py-1 !px-2.5 !text-xs"
                  >
                    Load &amp; Edit
                  </button>
                  <button
                    type="button"
                    onClick={() => handleDelete(it.id)}
                    className="rounded-lg border border-red-200 px-2.5 py-1 text-xs text-red-700 hover:bg-red-50"
                  >
                    Delete
                  </button>
                </div>
              </div>
              <ol className="list-decimal list-inside text-xs text-heritage-brown space-y-1">
                {(it.stops || []).map((s) => (
                  <li key={s.id}>
                    {s.place?.name} (~{s.estimated_duration_mins} mins)
                  </li>
                ))}
              </ol>
            </div>
          ))}
        </div>
      </section>
    </div>
  );
}
