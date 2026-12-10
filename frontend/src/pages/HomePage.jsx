import React, { useEffect, useState } from 'react';
import { Link } from 'react-router-dom';
import { Compass, Map, Sparkles, ArrowRight, EyeOff, CalendarClock, ShieldCheck, MapPin } from 'lucide-react';
import { fetchCities, fetchIksCategories, fetchPlaces } from '../api/client';
import { useLanguage } from '../i18n/LanguageContext';
import PlaceCard from '../components/PlaceCard';
import LoadingState from '../components/LoadingState';

export default function HomePage() {
  const { language, t } = useLanguage();
  const [cities, setCities] = useState([]);
  const [popularPlaces, setPopularPlaces] = useState([]);
  const [hiddenPlaces, setHiddenPlaces] = useState([]);
  const [iksList, setIksList] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    let active = true;
    setLoading(true);
    Promise.all([
      fetchCities(),
      fetchPlaces({ city: 'mysuru', popular: true, lang: language }),
      fetchPlaces({ hidden_gem: true, lang: language }),
      fetchIksCategories(),
    ])
      .then(([cityData, popular, hidden, iks]) => {
        if (!active) return;
        setCities(cityData);
        setPopularPlaces(popular.slice(0, 6));
        setHiddenPlaces(hidden.slice(0, 3));
        setIksList(iks);
      })
      .catch(() => {})
      .finally(() => {
        if (active) setLoading(false);
      });

    return () => {
      active = false;
    };
  }, [language]);

  const totalPlaces = cities.reduce((sum, c) => sum + (c.place_count || 0), 0);
  const mysuru = cities.find((c) => c.slug === 'mysuru') || cities[0];

  return (
    <div className="space-y-16 pb-10">
      {/* Hero Banner */}
      <section className="relative overflow-hidden border-b border-sandstone-300 bg-gradient-to-br from-ivory-50 via-ivory-100 to-sandstone-200/70">
        <div className="mx-auto max-w-7xl px-4 py-14 sm:px-6 lg:px-8 lg:py-20">
          <div className="grid gap-10 lg:grid-cols-12 lg:items-center">
            <div className="lg:col-span-7 space-y-6">
              <div className="inline-flex items-center gap-2 rounded-full border border-heritage-gold/40 bg-ivory-50 px-3.5 py-1 text-xs font-semibold text-heritage-brown">
                <ShieldCheck className="w-4 h-4 text-heritage-gold" />
                Pan-India Source-Grounded Heritage &amp; IKS Platform
              </div>

              <h1 className="font-serif text-3xl sm:text-5xl font-bold tracking-tight text-heritage-dark leading-tight">
                {t.heroTitle}
              </h1>

              <p className="text-base sm:text-lg text-heritage-muted leading-relaxed max-w-2xl">
                {t.heroSubtitle}
              </p>

              <div className="flex flex-wrap gap-3 pt-1">
                <Link to="/cities" className="heritage-btn-primary">
                  {t.exploreMysuru} &amp; All States <ArrowRight className="w-4 h-4" />
                </Link>
                <Link to="/map" className="heritage-btn-secondary">
                  <Map className="w-4 h-4 text-heritage-gold" /> {t.openMap}
                </Link>
                <Link to="/ai-guide" className="heritage-btn-secondary">
                  <Sparkles className="w-4 h-4 text-heritage-gold" /> {t.askGuide}
                </Link>
              </div>
            </div>

            <div className="lg:col-span-5">
              <div className="heritage-card p-6 bg-ivory-50/90 space-y-4">
                <div className="flex items-center justify-between border-b border-sandstone-200 pb-3">
                  <div>
                    <span className="text-xs font-semibold uppercase tracking-wider text-heritage-gold">
                      Flagship Demonstration City
                    </span>
                    <h2 className="font-serif text-2xl font-bold text-heritage-brown">
                      {mysuru ? `${mysuru.name}, ${mysuru.state}` : 'Mysuru, Karnataka'}
                    </h2>
                  </div>
                  <Compass className="w-8 h-8 text-heritage-gold" />
                </div>

                <p className="text-sm text-heritage-muted leading-relaxed">
                  {mysuru?.description ||
                    'Explore Indo-Saracenic palaces, 9th-century river-island temples, gravity-fed canal engineering, and rare palm-leaf manuscript archives alongside cities from every Indian state.'}
                </p>

                <div className="grid grid-cols-3 gap-3 pt-2 text-center">
                  <div className="rounded-lg bg-sandstone-100 p-3">
                    <div className="font-serif text-xl font-bold text-heritage-brown">{cities.length || 32}</div>
                    <div className="text-[11px] text-heritage-muted">Heritage Cities</div>
                  </div>
                  <div className="rounded-lg bg-sandstone-100 p-3">
                    <div className="font-serif text-xl font-bold text-heritage-brown">{totalPlaces || 197}</div>
                    <div className="text-[11px] text-heritage-muted">Verified Sites</div>
                  </div>
                  <div className="rounded-lg bg-sandstone-100 p-3">
                    <div className="font-serif text-xl font-bold text-heritage-brown">7</div>
                    <div className="text-[11px] text-heritage-muted">IKS Pillars</div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {loading ? (
        <LoadingState />
      ) : (
        <>
          {/* Pan-India State Cities Directory */}
          <section className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
            <div className="flex flex-wrap items-end justify-between gap-4 mb-5">
              <div>
                <h2 className="font-serif text-2xl sm:text-3xl font-bold text-heritage-brown">
                  Heritage Cities Across Every Indian State
                </h2>
                <p className="text-sm text-heritage-muted mt-1">
                  Select any city across India&apos;s 28 states and union territories to explore 5–12 documented heritage sites per city.
                </p>
              </div>
              <Link to="/cities" className="text-sm font-semibold text-heritage-brown hover:text-heritage-gold inline-flex items-center gap-1">
                Search &amp; Filter All Cities <ArrowRight className="w-4 h-4" />
              </Link>
            </div>

            <div className="grid gap-3 sm:grid-cols-2 md:grid-cols-3 lg:grid-cols-4">
              {cities.map((c) => (
                <Link
                  key={c.id}
                  to={`/cities?city=${c.slug}`}
                  className="heritage-card p-3.5 hover:border-heritage-gold transition-colors flex items-center justify-between gap-2"
                >
                  <div className="min-w-0">
                    <div className="font-serif font-bold text-sm text-heritage-brown truncate">
                      {c.name}
                    </div>
                    <div className="text-xs text-heritage-muted flex items-center gap-1 truncate">
                      <MapPin className="w-3 h-3 text-heritage-gold shrink-0" />
                      {c.state}
                    </div>
                  </div>
                  <span className="shrink-0 rounded-full bg-sandstone-200 px-2.5 py-0.5 text-xs font-semibold text-heritage-brown">
                    {c.place_count} sites
                  </span>
                </Link>
              ))}
            </div>
          </section>

          {/* Popular Landmarks (Mysuru Flagship) */}
          <section className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
            <div className="flex flex-wrap items-end justify-between gap-4 mb-6">
              <div>
                <h2 className="font-serif text-2xl sm:text-3xl font-bold text-heritage-brown">
                  {t.popularSites} (Mysuru Showcase)
                </h2>
                <p className="text-sm text-heritage-muted mt-1">
                  Documented monuments, temples, royal residences, and living markets in Mysuru &amp; Srirangapatna.
                </p>
              </div>
              <Link to="/cities?city=mysuru" className="text-sm font-semibold text-heritage-brown hover:text-heritage-gold inline-flex items-center gap-1">
                View all Mysuru sites <ArrowRight className="w-4 h-4" />
              </Link>
            </div>

            <div className="grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
              {popularPlaces.map((place) => (
                <PlaceCard key={place.id} place={place} />
              ))}
            </div>
          </section>

          {/* IKS Highlights */}
          <section className="bg-sandstone-100/70 border-y border-sandstone-300 py-14">
            <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
              <div className="flex flex-wrap items-end justify-between gap-4 mb-8">
                <div>
                  <h2 className="font-serif text-2xl sm:text-3xl font-bold text-heritage-brown">
                    {t.iksBanner}
                  </h2>
                  <p className="text-sm text-heritage-muted mt-1">
                    Connecting monuments across India with Vastu, hydraulic engineering, astronomy, manuscripts, and traditional crafts.
                  </p>
                </div>
                <Link to="/iks" className="heritage-btn-secondary">
                  Explore All 7 IKS Categories <ArrowRight className="w-4 h-4" />
                </Link>
              </div>

              <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
                {iksList.slice(0, 4).map((cat) => (
                  <Link
                    key={cat.id}
                    to={`/iks?category=${cat.slug}`}
                    className="heritage-card p-5 hover:border-heritage-gold transition-colors"
                  >
                    <div className="flex items-center justify-between mb-2">
                      <Compass className="w-5 h-5 text-heritage-gold" />
                      <span className="text-xs font-semibold text-heritage-terracotta">
                        {cat.connection_count} links
                      </span>
                    </div>
                    <h3 className="font-serif text-base font-bold text-heritage-brown mb-1.5">
                      {cat.name}
                    </h3>
                    <p className="text-xs text-heritage-muted line-clamp-3">{cat.summary}</p>
                  </Link>
                ))}
              </div>
            </div>
          </section>

          {/* Hidden Heritage + Itinerary CTA */}
          <section className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8 space-y-12">
            <div>
              <div className="flex flex-wrap items-end justify-between gap-4 mb-6">
                <div>
                  <div className="inline-flex items-center gap-1.5 text-xs font-semibold uppercase tracking-wider text-heritage-gold mb-1">
                    <EyeOff className="w-4 h-4" /> Offbeat &amp; Community Curated
                  </div>
                  <h2 className="font-serif text-2xl sm:text-3xl font-bold text-heritage-brown">
                    {t.hiddenGems}
                  </h2>
                </div>
                <Link to="/hidden-heritage" className="text-sm font-semibold text-heritage-brown hover:text-heritage-gold inline-flex items-center gap-1">
                  Discover &amp; Submit Sites <ArrowRight className="w-4 h-4" />
                </Link>
              </div>

              <div className="grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
                {hiddenPlaces.map((place) => (
                  <PlaceCard key={place.id} place={place} />
                ))}
              </div>
            </div>

            <div className="heritage-card p-8 bg-gradient-to-r from-heritage-brown to-heritage-dark text-ivory-50 flex flex-col md:flex-row items-start md:items-center justify-between gap-6">
              <div className="space-y-2 max-w-2xl">
                <div className="inline-flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-heritage-gold-light">
                  <CalendarClock className="w-4 h-4" /> Smart Heritage Routing
                </div>
                <h3 className="font-serif text-2xl font-bold">
                  Have 4 hours in any Indian heritage city? Build a Personalised Itinerary.
                </h3>
                <p className="text-sm text-sandstone-200">
                  Select your city, available hours, and interests—our planner orders verified landmarks geographically with estimated distances and editable stops.
                </p>
              </div>
              <Link
                to="/itinerary"
                className="shrink-0 inline-flex items-center gap-2 rounded-lg bg-heritage-gold px-5 py-3 text-sm font-semibold text-ivory-50 hover:bg-heritage-gold-light transition-colors"
              >
                Plan My Itinerary <ArrowRight className="w-4 h-4" />
              </Link>
            </div>
          </section>
        </>
      )}
    </div>
  );
}
