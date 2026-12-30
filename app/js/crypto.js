// Verschlüsselung des Dokuments mit WebCrypto.
// AES-GCM-256, Schlüssel per PBKDF2-SHA256 (600.000 Iterationen) aus der Passphrase,
// Salt 16 B pro Dokument, IV 12 B neu bei jedem Speichern, AAD = Format + Version.
// Der Schlüssel ist nicht extrahierbar und lebt nur im Speicher; die Passphrase wird nie gespeichert.

export const FORMAT = "reflexion-2026";
export const VERSION = 1;
export const KDF = "PBKDF2-SHA256";
export const ITERATIONS = 600000;
const MAX_ITERATIONS = 10000000; // Schutz vor manipulierten Umschlägen (Rechenzeit)
const SALT_BYTES = 16;
const IV_BYTES = 12;

const encoder = new TextEncoder();
const decoder = new TextDecoder();
const AAD = encoder.encode(`${FORMAT}/v${VERSION}`);

export function randomBytes(length) {
  return crypto.getRandomValues(new Uint8Array(length));
}

export function newSalt() {
  return randomBytes(SALT_BYTES);
}

function toBase64(bytes) {
  let binary = "";
  for (const byte of bytes) binary += String.fromCharCode(byte);
  return btoa(binary);
}

function fromBase64(text) {
  const binary = atob(text);
  return Uint8Array.from(binary, (char) => char.charCodeAt(0));
}

export async function deriveKey(passphrase, salt, iterations = ITERATIONS) {
  const material = await crypto.subtle.importKey(
    "raw", encoder.encode(passphrase), "PBKDF2", false, ["deriveKey"]);
  return crypto.subtle.deriveKey(
    { name: "PBKDF2", hash: "SHA-256", salt, iterations },
    material, { name: "AES-GCM", length: 256 }, false, ["encrypt", "decrypt"]);
}

/** Verschlüsselt Klartext zu einem versionierten Umschlag (neuer IV pro Aufruf). */
export async function seal(key, salt, plaintext) {
  const iv = randomBytes(IV_BYTES);
  const ciphertext = await crypto.subtle.encrypt(
    { name: "AES-GCM", iv, additionalData: AAD }, key, encoder.encode(plaintext));
  return {
    format: FORMAT, v: VERSION, kdf: KDF, iter: ITERATIONS,
    salt: toBase64(salt), iv: toBase64(iv), ct: toBase64(new Uint8Array(ciphertext)),
  };
}

export function isEnvelope(value) {
  return Boolean(value) && typeof value === "object" && value.format === FORMAT &&
    typeof value.ct === "string";
}

function checkEnvelope(envelope) {
  if (!isEnvelope(envelope) || envelope.v !== VERSION || envelope.kdf !== KDF) {
    throw new Error("Unbekanntes Dateiformat.");
  }
  if (!Number.isInteger(envelope.iter) || envelope.iter < ITERATIONS || envelope.iter > MAX_ITERATIONS) {
    throw new Error("Ungültige Schlüsselparameter.");
  }
  const salt = fromBase64(envelope.salt);
  const iv = fromBase64(envelope.iv);
  if (salt.length !== SALT_BYTES || iv.length !== IV_BYTES) {
    throw new Error("Ungültige Schlüsselparameter.");
  }
  return { salt, iv, ciphertext: fromBase64(envelope.ct) };
}

/**
 * Entschlüsselt einen Umschlag. Liefert {key, salt, plaintext}.
 * Falsche Passphrase oder manipulierte Daten → Fehler (AES-GCM prüft die Integrität).
 */
export async function open(passphrase, envelope) {
  const { salt, iv, ciphertext } = checkEnvelope(envelope);
  const key = await deriveKey(passphrase, salt, envelope.iter);
  const plain = await crypto.subtle.decrypt({ name: "AES-GCM", iv, additionalData: AAD }, key, ciphertext);
  return { key, salt, plaintext: decoder.decode(plain) };
}
