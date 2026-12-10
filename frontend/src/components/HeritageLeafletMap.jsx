import React, { useEffect, useRef } from 'react';
import L from 'leaflet';

export default function HeritageLeafletMap({
  places = [],
  center = [12.3039, 76.6547],
  zoom = 13,
  radiusKm = null,
  selectedPlaceId = null,
  onSelectPlace = null,
  routeCoordinates = null,
  heightClass = 'h-[500px]',
}) {
  const containerRef = useRef(null);
  const mapRef = useRef(null);
  const layerGroupRef = useRef(null);

  useEffect(() => {
    if (!containerRef.current || mapRef.current) return;

    const map = L.map(containerRef.current, {
      center,
      zoom,
      scrollWheelZoom: true,
    });

    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
      attribution: '&copy; OpenStreetMap contributors',
      maxZoom: 19,
    }).addTo(map);

    layerGroupRef.current = L.layerGroup().addTo(map);
    mapRef.current = map;

    return () => {
      map.remove();
      mapRef.current = null;
      layerGroupRef.current = null;
    };
  }, []);

  useEffect(() => {
    const map = mapRef.current;
    const group = layerGroupRef.current;
    if (!map || !group) return;

    group.clearLayers();

    if (radiusKm && center) {
      L.circle(center, {
        radius: radiusKm * 1000,
        color: '#B8860B',
        fillColor: '#D9C5A0',
        fillOpacity: 0.14,
        weight: 1.5,
        dashArray: '5, 5',
      }).addTo(group);
    }

    if (routeCoordinates && routeCoordinates.length > 1) {
      L.polyline(routeCoordinates, {
        color: '#9E472A',
        weight: 3.5,
        opacity: 0.85,
        dashArray: '6, 6',
      }).addTo(group);
    }

    const bounds = [];

    places.forEach((place, idx) => {
      const lat = Number(place.latitude);
      const lng = Number(place.longitude);
      if (Number.isNaN(lat) || Number.isNaN(lng)) return;

      bounds.push([lat, lng]);
      const isSelected = selectedPlaceId === place.id;
      const fillColor = isSelected
        ? '#9E472A'
        : place.is_hidden_gem
          ? '#B8860B'
          : '#3B2818';

      const marker = L.circleMarker([lat, lng], {
        radius: isSelected ? 11 : 8,
        fillColor,
        color: '#FAF6EE',
        weight: 2.5,
        opacity: 1,
        fillOpacity: 0.95,
      }).addTo(group);

      const orderBadge = routeCoordinates ? `<strong>Stop ${idx + 1}:</strong> ` : '';
      const distText =
        place.estimated_distance_km !== undefined
          ? `<div style="font-size:11px;color:#6E5540;margin-top:4px;">~${place.estimated_distance_km} km (est.)</div>`
          : '';

      marker.bindPopup(
        `<div style="min-width:190px;font-family:Inter,sans-serif;">
          <div style="font-weight:700;color:#3B2818;font-size:13px;">${orderBadge}${place.name}</div>
          <div style="font-size:11px;color:#9E472A;margin-top:2px;">${place.category_name || 'Heritage Site'}</div>
          ${distText}
          <div style="margin-top:6px;display:flex;gap:8px;font-size:11px;">
            <a href="/places/${place.slug}" style="color:#3B2818;font-weight:600;text-decoration:underline;">View Details</a>
            <a href="https://www.openstreetmap.org/directions?to=${lat}%2C${lng}" target="_blank" rel="noreferrer" style="color:#B8860B;font-weight:600;text-decoration:underline;">OSM Directions</a>
          </div>
        </div>`
      );

      marker.on('click', () => {
        if (onSelectPlace) onSelectPlace(place);
      });
    });

    if (bounds.length > 1) {
      map.fitBounds(bounds, { padding: [36, 36], maxZoom: 14 });
    } else if (bounds.length === 1) {
      map.setView(bounds[0], 14);
    } else if (center) {
      map.setView(center, zoom);
    }
  }, [places, center, zoom, radiusKm, selectedPlaceId, routeCoordinates]);

  return (
    <div className={`w-full overflow-hidden rounded-xl border border-sandstone-300 shadow-sm ${heightClass}`}>
      <div ref={containerRef} className="w-full h-full" />
    </div>
  );
}
