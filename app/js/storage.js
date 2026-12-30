// Speicher-Abstraktion (Release 1: localStorage). Gespeichert wird nur der verschlüsselte Umschlag.

const PREFIX = "reflexion-2026:";
const DOC_KEY = `${PREFIX}doc`;

export function readEnvelope() {
  const raw = localStorage.getItem(DOC_KEY);
  if (raw === null) return null;
  try {
    return JSON.parse(raw);
  } catch {
    return null;
  }
}

export function writeEnvelope(envelope) {
  localStorage.setItem(DOC_KEY, JSON.stringify(envelope));
}

export function hasDocument() {
  return localStorage.getItem(DOC_KEY) !== null;
}

/** Bittet den Browser, die Daten nicht automatisch zu löschen (falls unterstützt). */
export async function requestPersistence() {
  if (navigator.storage && navigator.storage.persist) {
    try {
      await navigator.storage.persist();
    } catch {
      // nicht unterstützt – kein Problem
    }
  }
}

// Alle Projekte unter <user>.github.io teilen sich eine Origin: nur eigene Einträge löschen
// (Präfix "reflexion"), nie Daten anderer Seiten derselben Origin (Security-Review R1, Befund I-2).
const OWN_NAME = /^reflexion/i;

/** Entfernt alle App-Schlüssel sowie eigene IndexedDB-Datenbanken und Caches. */
export async function clearAll() {
  for (const key of Object.keys(localStorage)) {
    if (key.startsWith(PREFIX)) localStorage.removeItem(key);
  }
  for (const key of Object.keys(sessionStorage)) {
    if (key.startsWith(PREFIX)) sessionStorage.removeItem(key);
  }
  if (window.indexedDB && indexedDB.databases) {
    const databases = (await indexedDB.databases()).filter((db) => OWN_NAME.test(db.name || ""));
    await Promise.all(databases.map((db) => new Promise((resolve) => {
      const request = indexedDB.deleteDatabase(db.name);
      request.onsuccess = request.onerror = request.onblocked = () => resolve();
    })));
  }
  if (window.caches) {
    const names = (await caches.keys()).filter((name) => OWN_NAME.test(name));
    await Promise.all(names.map((name) => caches.delete(name)));
  }
}
