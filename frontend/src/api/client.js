import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || '/api';

export const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 20000,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const fetchHealth = async () => {
  const { data } = await apiClient.get('/health');
  return data;
};

export const fetchCities = async (q = '') => {
  const { data } = await apiClient.get('/cities', { params: q ? { q } : {} });
  return data.cities;
};

export const createCity = async (payload) => {
  const { data } = await apiClient.post('/cities', payload);
  return data;
};

export const fetchCategories = async () => {
  const { data } = await apiClient.get('/categories');
  return data.categories;
};

export const fetchPlaces = async (params = {}) => {
  const { data } = await apiClient.get('/places', { params });
  return data.places;
};

export const fetchPlaceDetail = async (slugOrId, lang = 'en') => {
  const { data } = await apiClient.get(`/places/${slugOrId}`, { params: { lang } });
  return data.place;
};

export const fetchNearbyPlaces = async (slugOrId, radiusKm = 15, lang = 'en') => {
  const { data } = await apiClient.get(`/places/${slugOrId}/nearby`, {
    params: { radius_km: radiusKm, lang },
  });
  return data;
};

export const fetchIksCategories = async () => {
  const { data } = await apiClient.get('/iks');
  return data.iks_categories;
};

export const fetchHiddenHeritage = async (params = {}) => {
  const { data } = await apiClient.get('/hidden-heritage', { params });
  return data;
};

export const createCommunitySubmission = async (payload) => {
  const { data } = await apiClient.post('/community-submissions', payload);
  return data;
};

export const updateSubmissionStatus = async (id, payload, adminToken = 'demo-admin-verify') => {
  const { data } = await apiClient.patch(`/community-submissions/${id}/verify`, payload, {
    headers: { 'X-Admin-Token': adminToken },
  });
  return data;
};

export const generateItinerary = async (payload) => {
  const { data } = await apiClient.post('/itineraries/generate', payload);
  return data.itinerary;
};

export const fetchItineraries = async () => {
  const { data } = await apiClient.get('/itineraries');
  return data.itineraries;
};

export const saveItinerary = async (payload) => {
  const { data } = await apiClient.post('/itineraries', payload);
  return data;
};

export const updateItinerary = async (id, payload) => {
  const { data } = await apiClient.put(`/itineraries/${id}`, payload);
  return data;
};

export const deleteItinerary = async (id) => {
  const { data } = await apiClient.delete(`/itineraries/${id}`);
  return data;
};

export const askAiAssistant = async (payload) => {
  const { data } = await apiClient.post('/ai/chat', payload);
  return data;
};

export const askAiStoryteller = async (payload) => {
  const { data } = await apiClient.post('/ai/storyteller', payload);
  return data;
};
