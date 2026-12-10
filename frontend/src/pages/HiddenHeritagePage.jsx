import React, { useEffect, useState } from 'react';
import { EyeOff, PlusCircle, CheckCircle2, Clock, MapPin } from 'lucide-react';
import {
  createCommunitySubmission,
  fetchCities,
  fetchHiddenHeritage,
  updateSubmissionStatus,
} from '../api/client';
import { useLanguage } from '../i18n/LanguageContext';
import PlaceCard from '../components/PlaceCard';
import SourceBadge from '../components/SourceBadge';
import LoadingState from '../components/LoadingState';

export default function HiddenHeritagePage() {
  const { language } = useLanguage();
  const [cities, setCities] = useState([]);
  const [selectedCitySlug, setSelectedCitySlug] = useState('all');
  const [hiddenPlaces, setHiddenPlaces] = useState([]);
  const [uniquenessCats, setUniquenessCats] = useState([]);
  const [selectedUniqueness, setSelectedUniqueness] = useState('');
  const [submissions, setSubmissions] = useState([]);
  const [loading, setLoading] = useState(true);
  const [submitting, setSubmitting] = useState(false);
  const [feedback, setFeedback] = useState('');

  const [form, setForm] = useState({
    city_slug: 'mysuru',
    submitter_name: '',
    submitter_email: '',
    place_name: '',
    category_name: 'Cultural & Ecological Heritage',
    uniqueness_category: '',
    locality: '',
    latitude: '',
    longitude: '',
    description: '',
    historical_claim: '',
    iks_relevance: '',
    reference_notes: '',
  });

  useEffect(() => {
    fetchCities().then(setCities).catch(() => {});
  }, []);

  const loadData = async (city = selectedCitySlug, uniqueness = selectedUniqueness) => {
    setLoading(true);
    try {
      const data = await fetchHiddenHeritage({
        city,
        lang: language,
        ...(uniqueness ? { uniqueness } : {}),
      });
      setHiddenPlaces(data.hidden_places || []);
      setUniquenessCats(data.uniqueness_categories || []);
      setSubmissions(data.community_submissions || []);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadData(selectedCitySlug, selectedUniqueness);
  }, [selectedCitySlug, selectedUniqueness, language]);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setSubmitting(true);
    setFeedback('');
    try {
      await createCommunitySubmission(form);
      setFeedback(
        'Thank you! Your hidden heritage suggestion has been saved as "Pending Verification" for administrative review.'
      );
      setForm({
        city_slug: selectedCitySlug === 'all' ? 'mysuru' : selectedCitySlug,
        submitter_name: '',
        submitter_email: '',
        place_name: '',
        category_name: 'Cultural & Ecological Heritage',
        uniqueness_category: '',
        locality: '',
        latitude: '',
        longitude: '',
        description: '',
        historical_claim: '',
        iks_relevance: '',
        reference_notes: '',
      });
      await loadData(selectedCitySlug, selectedUniqueness);
    } catch (err) {
      setFeedback(err.response?.data?.error || 'Could not submit suggestion.');
    } finally {
      setSubmitting(false);
    }
  };

  const handleAdminStatusChange = async (id, status) => {
    try {
      await updateSubmissionStatus(id, {
        verification_status: status,
        reviewer_notes: `Status set to ${status} via Administrative Verification Review.`,
      });
      await loadData(selectedCitySlug, selectedUniqueness);
    } catch (err) {
      setFeedback(err.response?.data?.error || 'Could not update verification status.');
    }
  };

  return (
    <div className="mx-auto max-w-7xl px-4 py-10 sm:px-6 lg:px-8 space-y-12">
      <div className="flex flex-col md:flex-row md:items-end justify-between gap-4">
        <div>
          <div className="inline-flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-heritage-gold mb-1">
            <EyeOff className="w-4 h-4" /> Module 5 &bull; Offbeat &amp; Community Discovery
          </div>
          <h1 className="font-serif text-3xl font-bold text-heritage-brown">Hidden Heritage Discovery</h1>
          <p className="text-sm text-heritage-muted mt-1 max-w-3xl">
            Explore lesser-known heritage sites across Indian states categorized by historical uniqueness, and submit community suggestions with transparent verification.
          </p>
        </div>

        <div className="flex items-center gap-2">
          <MapPin className="w-4 h-4 text-heritage-gold" />
          <select
            value={selectedCitySlug}
            onChange={(e) => {
              setSelectedCitySlug(e.target.value);
              setSelectedUniqueness('');
            }}
            className="rounded-lg border border-sandstone-300 bg-ivory-50 px-3 py-2 text-xs font-medium text-heritage-brown"
          >
            <option value="all">All Cities Across India</option>
            {cities.map((c) => (
              <option key={c.id} value={c.slug}>
                {c.name}, {c.state}
              </option>
            ))}
          </select>
        </div>
      </div>

      {/* Uniqueness Filter Pills */}
      <div className="flex flex-wrap gap-2">
        <button
          type="button"
          onClick={() => setSelectedUniqueness('')}
          className={`rounded-full px-3.5 py-1.5 text-xs font-medium border ${
            selectedUniqueness === ''
              ? 'bg-heritage-brown text-ivory-50 border-heritage-brown'
              : 'bg-ivory-50 text-heritage-brown border-sandstone-300 hover:bg-sandstone-100'
          }`}
        >
          All Hidden Gems ({hiddenPlaces.length})
        </button>
        {uniquenessCats.slice(0, 12).map((cat) => (
          <button
            key={cat}
            type="button"
            onClick={() => setSelectedUniqueness(cat)}
            className={`rounded-full px-3.5 py-1.5 text-xs font-medium border ${
              selectedUniqueness === cat
                ? 'bg-heritage-brown text-ivory-50 border-heritage-brown'
                : 'bg-ivory-50 text-heritage-brown border-sandstone-300 hover:bg-sandstone-100'
            }`}
          >
            {cat}
          </button>
        ))}
      </div>

      {loading ? (
        <LoadingState />
      ) : (
        <div className="grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
          {hiddenPlaces.map((place) => (
            <PlaceCard key={place.id} place={place} />
          ))}
        </div>
      )}

      {/* Community Submissions & Verification Workflow */}
      <section className="grid gap-8 lg:grid-cols-12 pt-4 border-t border-sandstone-300">
        <div className="lg:col-span-5">
          <form onSubmit={handleSubmit} className="heritage-card p-6 space-y-4">
            <div className="flex items-center gap-2">
              <PlusCircle className="w-5 h-5 text-heritage-gold" />
              <h2 className="font-serif text-xl font-bold text-heritage-brown">
                Suggest a Lesser-Known Heritage Place
              </h2>
            </div>
            <p className="text-xs text-heritage-muted">
              Community suggestions are clearly tagged and reviewed by administrators before entering verified historical records.
            </p>

            {feedback && (
              <div className="rounded-lg border border-heritage-gold/40 bg-sandstone-100 p-3 text-xs text-heritage-brown">
                {feedback}
              </div>
            )}

            <select
              value={form.city_slug}
              onChange={(e) => setForm({ ...form, city_slug: e.target.value })}
              className="w-full rounded-lg border border-sandstone-300 bg-ivory-100 px-3 py-2 text-sm text-heritage-brown"
            >
              {cities.map((c) => (
                <option key={c.id} value={c.slug}>
                  {c.name}, {c.state}
                </option>
              ))}
            </select>

            <div className="grid gap-3 sm:grid-cols-2">
              <input
                required
                placeholder="Your Name *"
                value={form.submitter_name}
                onChange={(e) => setForm({ ...form, submitter_name: e.target.value })}
                className="rounded-lg border border-sandstone-300 bg-ivory-100 px-3 py-2 text-sm"
              />
              <input
                type="email"
                placeholder="Email (optional)"
                value={form.submitter_email}
                onChange={(e) => setForm({ ...form, submitter_email: e.target.value })}
                className="rounded-lg border border-sandstone-300 bg-ivory-100 px-3 py-2 text-sm"
              />
            </div>

            <input
              required
              placeholder="Heritage Place Name *"
              value={form.place_name}
              onChange={(e) => setForm({ ...form, place_name: e.target.value })}
              className="w-full rounded-lg border border-sandstone-300 bg-ivory-100 px-3 py-2 text-sm"
            />

            <div className="grid gap-3 sm:grid-cols-2">
              <select
                value={form.category_name}
                onChange={(e) => setForm({ ...form, category_name: e.target.value })}
                className="rounded-lg border border-sandstone-300 bg-ivory-100 px-3 py-2 text-sm"
              >
                <option>Monuments &amp; Palaces</option>
                <option>Forts &amp; Historic Precincts</option>
                <option>Temples &amp; Sacred Sites</option>
                <option>Museums &amp; Archives</option>
                <option>Heritage Streets &amp; Markets</option>
                <option>Cultural &amp; Ecological Heritage</option>
              </select>
              <input
                placeholder="Uniqueness (e.g., Stepwell, Guild)"
                value={form.uniqueness_category}
                onChange={(e) => setForm({ ...form, uniqueness_category: e.target.value })}
                className="rounded-lg border border-sandstone-300 bg-ivory-100 px-3 py-2 text-sm"
              />
            </div>

            <input
              required
              placeholder="Locality / Area *"
              value={form.locality}
              onChange={(e) => setForm({ ...form, locality: e.target.value })}
              className="w-full rounded-lg border border-sandstone-300 bg-ivory-100 px-3 py-2 text-sm"
            />

            <div className="grid gap-3 sm:grid-cols-2">
              <input
                type="number"
                step="any"
                placeholder="Latitude (optional)"
                value={form.latitude}
                onChange={(e) => setForm({ ...form, latitude: e.target.value })}
                className="rounded-lg border border-sandstone-300 bg-ivory-100 px-3 py-2 text-sm"
              />
              <input
                type="number"
                step="any"
                placeholder="Longitude (optional)"
                value={form.longitude}
                onChange={(e) => setForm({ ...form, longitude: e.target.value })}
                className="rounded-lg border border-sandstone-300 bg-ivory-100 px-3 py-2 text-sm"
              />
            </div>

            <textarea
              required
              rows={3}
              placeholder="Description of the place and why it is historically significant *"
              value={form.description}
              onChange={(e) => setForm({ ...form, description: e.target.value })}
              className="w-full rounded-lg border border-sandstone-300 bg-ivory-100 px-3 py-2 text-sm"
            />

            <input
              placeholder="IKS Relevance (e.g., Vastu, Water Conservation, Craft)"
              value={form.iks_relevance}
              onChange={(e) => setForm({ ...form, iks_relevance: e.target.value })}
              className="w-full rounded-lg border border-sandstone-300 bg-ivory-100 px-3 py-2 text-sm"
            />

            <input
              placeholder="Reference / Source Notes (book, archive, oral history)"
              value={form.reference_notes}
              onChange={(e) => setForm({ ...form, reference_notes: e.target.value })}
              className="w-full rounded-lg border border-sandstone-300 bg-ivory-100 px-3 py-2 text-sm"
            />

            <button type="submit" disabled={submitting} className="heritage-btn-primary w-full">
              {submitting ? 'Submitting...' : 'Submit Heritage Suggestion'}
            </button>
          </form>
        </div>

        <div className="lg:col-span-7 space-y-4">
          <div>
            <h2 className="font-serif text-xl font-bold text-heritage-brown">
              Community Submissions &amp; Administrative Verification Queue
            </h2>
            <p className="text-xs text-heritage-muted">
              Distinguished from primary verified records until reviewed. Use the verification controls to test moderation.
            </p>
          </div>

          <div className="space-y-4">
            {submissions.map((sub) => (
              <div key={sub.id} className="heritage-card p-5 space-y-3">
                <div className="flex flex-wrap items-start justify-between gap-2">
                  <div>
                    <div className="flex flex-wrap items-center gap-2 mb-1">
                      <SourceBadge type="community" />
                      <SourceBadge type={sub.verification_status} />
                    </div>
                    <h3 className="font-serif text-lg font-bold text-heritage-brown">{sub.place_name}</h3>
                    <p className="text-xs text-heritage-muted">
                      {sub.city_name ? `${sub.city_name} • ` : ''}
                      {sub.locality} &bull; {sub.category_name} &bull; Submitted by {sub.submitter_name}
                    </p>
                  </div>
                </div>

                <p className="text-sm text-heritage-brown leading-relaxed">{sub.description}</p>

                {sub.iks_relevance && (
                  <p className="text-xs text-heritage-terracotta">
                    <strong>IKS Relevance:</strong> {sub.iks_relevance}
                  </p>
                )}
                {sub.reference_notes && (
                  <p className="text-xs text-heritage-muted">
                    <strong>Submitted References:</strong> {sub.reference_notes}
                  </p>
                )}
                {sub.reviewer_notes && (
                  <p className="text-xs text-heritage-sage bg-heritage-sage/10 rounded-md px-3 py-1.5">
                    <strong>Admin Reviewer Note:</strong> {sub.reviewer_notes}
                  </p>
                )}

                <div className="pt-2 border-t border-sandstone-200 flex flex-wrap items-center gap-2">
                  <span className="text-[11px] font-semibold text-heritage-muted mr-1">
                    Admin Verification:
                  </span>
                  <button
                    type="button"
                    onClick={() => handleAdminStatusChange(sub.id, 'under_review')}
                    className="inline-flex items-center gap-1 rounded-md border border-amber-300 bg-amber-50 px-2.5 py-1 text-xs font-medium text-amber-900 hover:bg-amber-100"
                  >
                    <Clock className="w-3 h-3" /> Under Review
                  </button>
                  <button
                    type="button"
                    onClick={() => handleAdminStatusChange(sub.id, 'verified')}
                    className="inline-flex items-center gap-1 rounded-md border border-heritage-sage/40 bg-heritage-sage/10 px-2.5 py-1 text-xs font-medium text-heritage-sage hover:bg-heritage-sage/20"
                  >
                    <CheckCircle2 className="w-3 h-3" /> Mark Verified
                  </button>
                  <button
                    type="button"
                    onClick={() => handleAdminStatusChange(sub.id, 'rejected')}
                    className="inline-flex items-center gap-1 rounded-md border border-red-200 bg-red-50 px-2.5 py-1 text-xs font-medium text-red-800 hover:bg-red-100"
                  >
                    Needs Evidence
                  </button>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>
    </div>
  );
}
