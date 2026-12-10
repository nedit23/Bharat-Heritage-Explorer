import React from 'react';
import { Link } from 'react-router-dom';
import { Landmark } from 'lucide-react';

export default function Footer() {
  return (
    <footer className="border-t border-sandstone-300 bg-heritage-dark text-ivory-200 mt-16">
      <div className="mx-auto max-w-7xl px-4 py-10 sm:px-6 lg:px-8">
        <div className="grid gap-8 md:grid-cols-3">
          <div>
            <div className="flex items-center gap-2 mb-3">
              <Landmark className="h-5 w-5 text-heritage-gold-light" />
              <span className="font-serif text-lg font-bold text-ivory-50">Bharat Heritage Explorer</span>
            </div>
            <p className="text-sm text-sandstone-200 leading-relaxed">
              An AI-powered, source-grounded tourism and Indian Knowledge Systems (IKS) discovery platform,
              demonstrating Mysuru and extensible across India.
            </p>
          </div>

          <div>
            <h4 className="font-serif text-sm font-semibold text-heritage-gold-light uppercase tracking-wider mb-3">
              Explore Modules
            </h4>
            <ul className="space-y-1.5 text-sm text-sandstone-200">
              <li><Link to="/cities" className="hover:text-ivory-50">City Discovery</Link></li>
              <li><Link to="/map" className="hover:text-ivory-50">Interactive Heritage Map</Link></li>
              <li><Link to="/iks" className="hover:text-ivory-50">Indian Knowledge Systems</Link></li>
              <li><Link to="/hidden-heritage" className="hover:text-ivory-50">Hidden Heritage &amp; Community</Link></li>
              <li><Link to="/itinerary" className="hover:text-ivory-50">Personalised Itinerary</Link></li>
            </ul>
          </div>

          <div>
            <h4 className="font-serif text-sm font-semibold text-heritage-gold-light uppercase tracking-wider mb-3">
              Historical Integrity
            </h4>
            <p className="text-sm text-sandstone-200 leading-relaxed">
              Verified historical records are separated from community submissions and AI summaries.
              Distances and visit durations are estimates; verify official timings locally before travel.
            </p>
          </div>
        </div>

        <div className="mt-8 border-t border-heritage-brown pt-6 text-xs text-sandstone-300 flex flex-col sm:flex-row justify-between gap-2">
          <span>Map data &copy; OpenStreetMap contributors via Leaflet</span>
          <span>Multilingual ready: English, Kannada, Hindi, Tamil, Telugu</span>
        </div>
      </div>
    </footer>
  );
}
