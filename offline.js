export function saveOffline(key, data) {
  localStorage.setItem(key, JSON.stringify(data));
}

export function loadOffline(key) {
  const data = localStorage.getItem(key);
  return data ? JSON.parse(data) : null;
}
