import React, { useState } from 'react';
import { Landmark } from 'lucide-react';

export default function FallbackImage({ src, alt, className = '' }) {
  const [failed, setFailed] = useState(false);

  if (!src || failed) {
    return (
      <div
        className={`flex flex-col items-center justify-center bg-gradient-to-br from-sandstone-100 via-sandstone-200 to-sandstone-300 text-heritage-brown p-5 border-b border-sandstone-300 ${className}`}
      >
        <div className="flex h-12 w-12 items-center justify-center rounded-full border border-heritage-gold/50 bg-ivory-50/80 mb-2 shadow-sm">
          <Landmark className="w-6 h-6 text-heritage-gold" />
        </div>
        <span className="font-serif text-sm font-semibold text-center line-clamp-2 max-w-[220px]">
          {alt || 'Indian Heritage Landmark'}
        </span>
        <span className="text-[10px] uppercase tracking-widest text-heritage-muted mt-1">
          Verified Heritage Record
        </span>
      </div>
    );
  }

  return (
    <img
      src={src}
      alt={alt}
      loading="lazy"
      onError={() => setFailed(true)}
      className={className}
    />
  );
}
