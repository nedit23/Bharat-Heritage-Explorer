import React, { useState } from 'react';
import { Link, NavLink } from 'react-router-dom';
import { Globe, Landmark, Menu, X } from 'lucide-react';
import { useLanguage } from '../i18n/LanguageContext';

export default function Navbar() {
  const { language, setLanguage, languages, t } = useLanguage();
  const [mobileOpen, setMobileOpen] = useState(false);

  const navItems = [
    { to: '/', label: t.nav.home, end: true },
    { to: '/cities', label: t.nav.cities },
    { to: '/map', label: t.nav.map },
    { to: '/iks', label: t.nav.iks },
    { to: '/hidden-heritage', label: t.nav.hidden },
    { to: '/ai-guide', label: t.nav.ai },
    { to: '/itinerary', label: t.nav.itinerary },
  ];

  return (
    <header className="sticky top-0 z-40 border-b border-sandstone-300 bg-ivory-50/95 backdrop-blur-md">
      <div className="mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
        <div className="flex h-16 items-center justify-between gap-4">
          <Link to="/" className="flex items-center gap-2.5 shrink-0">
            <div className="flex h-9 w-9 items-center justify-center rounded-lg bg-heritage-brown text-heritage-gold-light">
              <Landmark className="h-5 w-5" />
            </div>
            <div>
              <span className="block font-serif text-base font-bold text-heritage-brown leading-tight">
                {t.brand}
              </span>
              <span className="hidden sm:block text-[11px] text-heritage-muted leading-none">
                {t.tagline}
              </span>
            </div>
          </Link>

          <nav className="hidden lg:flex items-center gap-1" aria-label="Main navigation">
            {navItems.map((item) => (
              <NavLink
                key={item.to}
                to={item.to}
                end={item.end}
                className={({ isActive }) =>
                  `rounded-lg px-3 py-2 text-sm font-medium transition-colors whitespace-nowrap ${
                    isActive
                      ? 'bg-heritage-brown text-ivory-50'
                      : 'text-heritage-brown hover:bg-sandstone-100'
                  }`
                }
              >
                {item.label}
              </NavLink>
            ))}
          </nav>

          <div className="flex items-center gap-2">
            <div className="flex items-center gap-1.5 rounded-lg border border-sandstone-300 bg-ivory-100 px-2.5 py-1.5">
              <Globe className="h-4 w-4 text-heritage-gold" />
              <select
                aria-label="Select Language"
                value={language}
                onChange={(e) => setLanguage(e.target.value)}
                className="bg-transparent text-xs font-medium text-heritage-brown focus:outline-none cursor-pointer"
              >
                {languages.map((lang) => (
                  <option key={lang.code} value={lang.code}>
                    {lang.nativeLabel}
                  </option>
                ))}
              </select>
            </div>

            <button
              type="button"
              onClick={() => setMobileOpen((prev) => !prev)}
              className="lg:hidden rounded-lg border border-sandstone-300 p-2 text-heritage-brown hover:bg-sandstone-100"
              aria-label="Toggle Navigation"
            >
              {mobileOpen ? <X className="h-5 w-5" /> : <Menu className="h-5 w-5" />}
            </button>
          </div>
        </div>

        {mobileOpen && (
          <nav className="lg:hidden border-t border-sandstone-200 py-3 space-y-1">
            {navItems.map((item) => (
              <NavLink
                key={item.to}
                to={item.to}
                end={item.end}
                onClick={() => setMobileOpen(false)}
                className={({ isActive }) =>
                  `block rounded-lg px-3 py-2 text-sm font-medium ${
                    isActive
                      ? 'bg-heritage-brown text-ivory-50'
                      : 'text-heritage-brown hover:bg-sandstone-100'
                  }`
                }
              >
                {item.label}
              </NavLink>
            ))}
          </nav>
        )}
      </div>
    </header>
  );
}
