import React, { useEffect, useState } from 'react';
import { Link, useSearchParams } from 'react-router-dom';
import { Compass, ExternalLink, ArrowRight, BookOpen } from 'lucide-react';
import { fetchIksCategories } from '../api/client';
import LoadingState from '../components/LoadingState';
import FallbackImage from '../components/FallbackImage';

export default function IksExplorerPage() {
  const [searchParams, setSearchParams] = useSearchParams();
  const [categories, setCategories] = useState([]);
  const [activeSlug, setActiveSlug] = useState(searchParams.get('category') || '');
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchIksCategories()
      .then((data) => {
        setCategories(data);
        const paramSlug = searchParams.get('category');
        if (paramSlug && data.some((c) => c.slug === paramSlug)) {
          setActiveSlug(paramSlug);
        } else if (data.length > 0 && !activeSlug) {
          setActiveSlug(data[0].slug);
        }
      })
      .finally(() => setLoading(false));
  }, []);

  const handleSelect = (slug) => {
    setActiveSlug(slug);
    setSearchParams({ category: slug });
  };

  if (loading) return <LoadingState message="Loading Indian Knowledge Systems..." />;

  const activeCategory = categories.find((c) => c.slug === activeSlug) || categories[0];

  return (
    <div className="mx-auto max-w-7xl px-4 py-10 sm:px-6 lg:px-8 space-y-8">
      <div>
        <div className="inline-flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-heritage-gold mb-1">
          <Compass className="w-4 h-4" /> Module 4 &bull; Knowledge Discovery
        </div>
        <h1 className="font-serif text-3xl font-bold text-heritage-brown">
          Indian Knowledge Systems (IKS) Explorer
        </h1>
        <p className="text-sm text-heritage-muted mt-1 max-w-3xl">
          Discover how Mysuru&apos;s monuments connect with Vastu Shastra, ancient engineering, gravity-fed water conservation,
          astronomy, sculpture, manuscript traditions, and living crafts.
        </p>
      </div>

      <div className="grid gap-6 lg:grid-cols-12">
        {/* 7 IKS Category Selector */}
        <aside className="lg:col-span-4 space-y-2">
          {categories.map((cat) => (
            <button
              key={cat.id}
              type="button"
              onClick={() => handleSelect(cat.slug)}
              className={`w-full text-left rounded-xl border p-4 transition-colors ${
                activeCategory?.slug === cat.slug
                  ? 'bg-heritage-brown text-ivory-50 border-heritage-brown shadow-sm'
                  : 'bg-ivory-50 text-heritage-brown border-sandstone-300 hover:bg-sandstone-100'
              }`}
            >
              <div className="flex items-center justify-between gap-2">
                <span className="font-serif font-bold text-sm">{cat.name}</span>
                <span
                  className={`rounded-full px-2 py-0.5 text-xs font-semibold ${
                    activeCategory?.slug === cat.slug
                      ? 'bg-heritage-gold text-ivory-50'
                      : 'bg-sandstone-200 text-heritage-brown'
                  }`}
                >
                  {cat.connection_count}
                </span>
              </div>
              <p
                className={`text-xs mt-1 line-clamp-2 ${
                  activeCategory?.slug === cat.slug ? 'text-sandstone-200' : 'text-heritage-muted'
                }`}
              >
                {cat.summary}
              </p>
            </button>
          ))}
        </aside>

        {/* Active IKS Category Details & Linked Heritage Places */}
        <div className="lg:col-span-8 space-y-6">
          {activeCategory && (
            <>
              <div className="heritage-card p-6 bg-gradient-to-br from-ivory-50 to-sandstone-100/70 space-y-3">
                <h2 className="font-serif text-2xl font-bold text-heritage-brown">
                  {activeCategory.name}
                </h2>
                <p className="text-sm font-medium text-heritage-terracotta">{activeCategory.summary}</p>
                <div className="border-t border-sandstone-200 pt-3">
                  <h3 className="text-xs font-bold uppercase tracking-wider text-heritage-muted mb-1 flex items-center gap-1.5">
                    <BookOpen className="w-3.5 h-3.5 text-heritage-gold" /> Historical Context
                  </h3>
                  <p className="text-sm text-heritage-brown leading-relaxed">
                    {activeCategory.historical_overview}
                  </p>
                </div>
              </div>

              <div className="space-y-4">
                <h3 className="font-serif text-xl font-bold text-heritage-brown">
                  Documented Heritage Connections ({activeCategory.connections?.length || 0})
                </h3>

                {activeCategory.connections && activeCategory.connections.length > 0 ? (
                  activeCategory.connections.map((conn) => (
                    <article key={conn.id} className="heritage-card overflow-hidden grid sm:grid-cols-12">
                      {conn.place && (
                        <div className="sm:col-span-4 h-44 sm:h-auto bg-sandstone-200">
                          <FallbackImage
                            src={conn.place.primary_image_url}
                            alt={conn.place.name}
                            className="w-full h-full object-cover"
                          />
                        </div>
                      )}
                      <div className="sm:col-span-8 p-5 space-y-2.5">
                        {conn.place && (
                          <Link
                            to={`/places/${conn.place.slug}`}
                            className="inline-flex items-center gap-1 text-xs font-semibold text-heritage-terracotta hover:underline"
                          >
                            {conn.place.name} <ArrowRight className="w-3 h-3" />
                          </Link>
                        )}
                        <h4 className="font-serif text-lg font-bold text-heritage-brown">
                          {conn.connection_title}
                        </h4>
                        <p className="text-sm text-heritage-brown leading-relaxed">{conn.explanation}</p>
                        <p className="text-xs text-heritage-muted">
                          <strong>Historical Context:</strong> {conn.historical_context}
                        </p>
                        <div className="pt-1 flex flex-wrap items-center justify-between gap-2">
                          <a
                            href={conn.reference_url}
                            target="_blank"
                            rel="noreferrer"
                            className="inline-flex items-center gap-1 text-xs font-medium text-heritage-brown hover:text-heritage-gold underline"
                          >
                            Source: {conn.supporting_reference} <ExternalLink className="w-3 h-3" />
                          </a>
                          {conn.place && (
                            <Link
                              to={`/places/${conn.place.slug}`}
                              className="text-xs font-semibold text-heritage-brown hover:text-heritage-gold"
                            >
                              Explore Monument &rarr;
                            </Link>
                          )}
                        </div>
                      </div>
                    </article>
                  ))
                ) : (
                  <div className="heritage-card p-6 text-sm text-heritage-muted">
                    No places mapped to this IKS category yet.
                  </div>
                )}
              </div>
            </>
          )}
        </div>
      </div>
    </div>
  );
}
