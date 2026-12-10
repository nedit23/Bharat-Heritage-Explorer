import React from 'react';
import { Link } from 'react-router-dom';
import { Clock, MapPin, Compass, ArrowRight } from 'lucide-react';
import FallbackImage from './FallbackImage';
import SourceBadge from './SourceBadge';

export default function PlaceCard({ place }) {
  return (
    <article className="heritage-card overflow-hidden flex flex-col">
      <div className="relative h-48 overflow-hidden bg-sandstone-200">
        <FallbackImage
          src={place.primary_image_url}
          alt={place.name}
          className="w-full h-full object-cover"
        />
        <div className="absolute top-3 left-3 flex flex-wrap gap-1.5">
          {place.category_name && (
            <span className="rounded-full bg-heritage-dark/80 backdrop-blur-sm px-2.5 py-0.5 text-xs font-medium text-ivory-50">
              {place.category_name}
            </span>
          )}
          {place.is_hidden_gem && (
            <span className="rounded-full bg-heritage-gold px-2.5 py-0.5 text-xs font-semibold text-ivory-50">
              Hidden Heritage
            </span>
          )}
        </div>
      </div>

      <div className="p-5 flex-1 flex flex-col">
        <div className="mb-2 flex items-center justify-between gap-2">
          <SourceBadge type={place.verification_status} />
          {place.estimated_distance_km !== undefined && (
            <span className="text-xs font-medium text-heritage-muted">
              ~{place.estimated_distance_km} km (est.)
            </span>
          )}
        </div>

        <h3 className="text-lg font-bold text-heritage-brown leading-snug mb-1.5">
          <Link to={`/places/${place.slug}`} className="hover:text-heritage-gold transition-colors">
            {place.name}
          </Link>
        </h3>

        {place.historical_period && (
          <p className="text-xs font-medium text-heritage-terracotta mb-2">{place.historical_period}</p>
        )}

        <p className="text-sm text-heritage-muted line-clamp-3 mb-4 flex-1">{place.short_summary}</p>

        {place.iks_tags && place.iks_tags.length > 0 && (
          <div className="flex flex-wrap gap-1.5 mb-4">
            {place.iks_tags.slice(0, 2).map((tag) => (
              <span
                key={tag.id}
                className="inline-flex items-center gap-1 rounded-md bg-sandstone-100 px-2 py-0.5 text-xs text-heritage-brown border border-sandstone-300"
              >
                <Compass className="w-3 h-3 text-heritage-gold" />
                {tag.name}
              </span>
            ))}
          </div>
        )}

        <div className="pt-3 border-t border-sandstone-200 flex items-center justify-between text-xs text-heritage-muted">
          <span className="inline-flex items-center gap-1">
            <Clock className="w-3.5 h-3.5" />~{place.suggested_duration_mins} mins
          </span>
          <span className="inline-flex items-center gap-1">
            <MapPin className="w-3.5 h-3.5" />
            {place.city_name || 'Mysuru'}
          </span>
          <Link
            to={`/places/${place.slug}`}
            className="inline-flex items-center gap-1 font-semibold text-heritage-brown hover:text-heritage-gold"
          >
            Explore <ArrowRight className="w-3.5 h-3.5" />
          </Link>
        </div>
      </div>
    </article>
  );
}
