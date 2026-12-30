// JS-Brücke: Start-/Passphrase-Bildschirm, Pyodide laden, DOM-Ereignisse an Python
// weiterreichen, Python-HTML einsetzen, verschlüsselt speichern, Export/Import/Löschen.
// Die gesamte Logik und alle Inhalte (inkl. Escaping) kommen aus Python (app/py/reflexion).

import { loadPyodide } from "../vendor/pyodide/pyodide.mjs";
import { isEnvelope, newSalt, deriveKey, open, seal } from "./crypto.js";
import { clearAll, hasDocument, readEnvelope, requestPersistence, writeEnvelope } from "./storage.js";

const MIN_PASSPHRASE = 10;
const MAX_IMPORT_BYTES = 5 * 1024 * 1024;
const SAVE_DELAY_MS = 300;

const $ = (selector, root = document) => root.querySelector(selector);
const $$ = (selector, root = document) => [...root.querySelectorAll(selector)];

let texts = {};
let session = null; // {key, salt} – nur im Speicher
let webapp = null;  // Python-Modul reflexion.webapp
let saveTimer = null;

// ---------- Rahmen / Clickjacking -------------------------------------------
if (window.top !== window.self) {
  document.documentElement.hidden = true;
  throw new Error("Einbetten in fremde Seiten ist nicht erlaubt.");
}

// ---------- Texte -------------------------------------------------------------
function text(key, params = {}) {
  let value = texts[key] ?? key;
  for (const [name, replacement] of Object.entries(params)) {
    value = value.replaceAll(`{${name}}`, String(replacement));
  }
  return value;
}

/** Setzt Text sicher (textContent); **fett** wird zu <strong>, Leerzeile zu Absatz. */
function renderRichText(element, value) {
  element.replaceChildren();
  const paragraphs = value.split("\n\n");
  for (const paragraph of paragraphs) {
    const target = paragraphs.length > 1 ? element.appendChild(document.createElement("p")) : element;
    paragraph.split("**").forEach((part, index) => {
      if (!part) return;
      if (index % 2 === 1) {
        target.appendChild(document.createElement("strong")).textContent = part;
      } else {
        target.appendChild(document.createTextNode(part));
      }
    });
  }
}

async function loadTexts() {
  const response = await fetch("content/texte.json");
  texts = await response.json();
  for (const element of $$("[data-text]")) {
    renderRichText(element, text(element.dataset.text, { min: MIN_PASSPHRASE }));
  }
}

// ---------- Bildschirme -------------------------------------------------------
function showScreen(id) {
  for (const screen of $$(".screen")) screen.hidden = screen.id !== id;
  document.body.dataset.screen = id;
  const heading = $(`#${id} h1`);
  if (heading) heading.focus();
}

function setBusy(button, busyKey) {
  if (!button.dataset.label) button.dataset.label = button.textContent;
  button.disabled = Boolean(busyKey);
  button.textContent = busyKey ? text(busyKey) : button.dataset.label;
}

function showFieldError(id, message) {
  const element = $(`#${id}`);
  element.textContent = message ? `⚠ ${message}` : "";
  element.hidden = !message;
}

function setStatus(key) {
  $("#save-status").textContent = key ? text(key) : "";
}

// ---------- Pyodide -----------------------------------------------------------
async function writePythonFiles(pyodide) {
  const manifest = await (await fetch("py/manifest.json")).json();
  for (const path of manifest.files) {
    const target = `/app/${path}`;
    pyodide.FS.mkdirTree(target.slice(0, target.lastIndexOf("/")));
    const content = new Uint8Array(await (await fetch(path)).arrayBuffer());
    pyodide.FS.writeFile(target, content);
  }
}

async function startPython() {
  const pyodide = await loadPyodide({ indexURL: new URL("../vendor/pyodide/", import.meta.url).href });
  await writePythonFiles(pyodide);
  pyodide.runPython("import sys; sys.path.insert(0, '/app/py')");
  return pyodide.pyimport("reflexion.webapp");
}

const pythonReady = startPython().then((module) => {
  webapp = module;
  document.documentElement.dataset.python = "ready";
  return module;
}).catch((error) => {
  console.error(error);
  document.documentElement.dataset.python = "error";
  $("#fatal").hidden = false;
  throw error;
});

function todayIso() {
  const now = new Date();
  const pad = (n) => String(n).padStart(2, "0");
  return `${now.getFullYear()}-${pad(now.getMonth() + 1)}-${pad(now.getDate())}`;
}

// ---------- Python-Antworten anwenden ----------------------------------------
function swapRegions(main, html) {
  // Regionen mit dem gerade fokussierten Element bleiben stehen (Fokus/Eingabe nicht unterbrechen).
  const template = document.createElement("template");
  template.innerHTML = html;
  for (const fresh of $$("[data-region]", template.content)) {
    const current = $(`[data-region="${CSS.escape(fresh.dataset.region)}"]`, main);
    if (!current || current.contains(document.activeElement)) continue;
    if (current.innerHTML !== fresh.innerHTML) current.replaceWith(fresh);
  }
}

function apply(responseJson) {
  const response = JSON.parse(responseJson);
  const main = $("#step");
  $("#chapter-nav").innerHTML = response.nav;
  if (response.regions_only) {
    swapRegions(main, response.main);
  } else {
    main.innerHTML = response.main;
  }
  if (response.navigated) {
    window.scrollTo(0, 0);
    const heading = $("h1", main);
    if (heading) {
      heading.focus();
      document.title = `${heading.textContent} – ${text("app.title")}`;
    }
  }
  if (response.error) console.warn(response.error);
  if (response.save) scheduleSave();
}

// ---------- Speichern ---------------------------------------------------------
function scheduleSave() {
  setStatus("app.saving");
  clearTimeout(saveTimer);
  saveTimer = setTimeout(saveNow, SAVE_DELAY_MS);
}

async function saveNow() {
  clearTimeout(saveTimer);
  saveTimer = null;
  if (!session || !webapp) return;
  try {
    writeEnvelope(await seal(session.key, session.salt, webapp.document_json()));
    setStatus("app.saved");
  } catch (error) {
    console.error(error);
    setStatus("app.save_error");
  }
}

// ---------- Start, Passphrase -------------------------------------------------
async function enterApp(plaintext) {
  const module = await pythonReady;
  apply(module.start(plaintext, todayIso()));
  showScreen("app");
  const heading = $("#step h1");
  if (heading) heading.focus();
  requestPersistence();
}

async function onCreate(event) {
  event.preventDefault();
  const first = $("#create-pass");
  const second = $("#create-pass-repeat");
  showFieldError("create-error", "");
  if (first.value.length < MIN_PASSPHRASE) {
    showFieldError("create-error", text("gate.create.too_short", { min: MIN_PASSPHRASE }));
    first.focus();
    return;
  }
  if (first.value !== second.value) {
    showFieldError("create-error", text("gate.create.mismatch"));
    second.focus();
    return;
  }
  const button = $("#create-submit");
  setBusy(button, "gate.working");
  const salt = newSalt();
  session = { key: await deriveKey(first.value, salt), salt };
  first.value = second.value = "";
  setBusy(button, webapp ? null : "app.loading");
  await enterApp(undefined); // undefined → None (null wäre JsNull)
  setBusy(button, null);
  await saveNow();
}

async function onUnlock(event) {
  event.preventDefault();
  const input = $("#unlock-pass");
  const button = $("#unlock-submit");
  showFieldError("unlock-error", "");
  setBusy(button, "gate.working");
  let opened;
  try {
    opened = await open(input.value, readEnvelope());
  } catch {
    setBusy(button, null);
    showFieldError("unlock-error", text("gate.unlock.error"));
    input.select();
    return;
  }
  input.value = "";
  session = { key: opened.key, salt: opened.salt };
  setBusy(button, webapp ? null : "app.loading");
  await enterApp(opened.plaintext);
  setBusy(button, null);
}

// ---------- Dialoge -----------------------------------------------------------
function confirmDialog(messageKey, { requireWord = null } = {}) {
  const dialog = $("#confirm-dialog");
  const input = $("#confirm-word");
  renderRichText($("#confirm-message"), text(messageKey));
  input.value = "";
  input.hidden = $("#confirm-word-label").hidden = !requireWord;
  dialog.returnValue = "";
  dialog.showModal();
  return new Promise((resolve) => {
    dialog.addEventListener("close", () => {
      resolve(dialog.returnValue === "ok" && (!requireWord || input.value.trim().toLowerCase() === requireWord));
    }, { once: true });
  });
}

async function wipeAndReload(messageKey) {
  if (!(await confirmDialog(messageKey, { requireWord: "löschen" }))) return;
  clearTimeout(saveTimer);
  session = null;
  await clearAll();
  location.reload();
}

function download(filename, content) {
  const url = URL.createObjectURL(new Blob([content], { type: "application/json" }));
  const link = document.createElement("a");
  link.href = url;
  link.download = filename;
  document.body.appendChild(link);
  link.click();
  link.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

async function onExport(event) {
  event.preventDefault();
  const readable = $("input[name=export-kind]:checked").value === "readable";
  const documentJson = webapp.document_json();
  const content = readable
    ? JSON.stringify(JSON.parse(documentJson), null, 2)
    : JSON.stringify(await seal(session.key, session.salt, documentJson));
  // Namen passen zu den .gitignore-Mustern (reflexion-backup*.json, reflexion-export*), damit Backups nie ins Repo geraten.
  const name = readable ? `reflexion-export-lesbar-${todayIso()}.json` : `reflexion-backup-2026-${todayIso()}.json`;
  download(name, content);
  $("#export-dialog").close();
}

async function readImportFile() {
  const file = $("#import-file").files[0];
  if (!file) throw new Error("Bitte wähle eine Datei aus.");
  if (file.size > MAX_IMPORT_BYTES) throw new Error("Die Datei ist zu groß (max. 5 MB).");
  const raw = await file.text();
  let parsed;
  try {
    parsed = JSON.parse(raw);
  } catch {
    throw new Error("Die Datei ist kein gültiges JSON.");
  }
  if (!isEnvelope(parsed)) return raw;
  try {
    return (await open($("#import-pass").value, parsed)).plaintext;
  } catch {
    throw new Error("Passphrase passt nicht oder die Datei ist beschädigt.");
  }
}

async function onImport(event) {
  event.preventDefault();
  const button = $("#import-submit");
  showFieldError("import-error", "");
  setBusy(button, "gate.working");
  try {
    const result = JSON.parse(webapp.validate_import(await readImportFile()));
    if (!result.ok) throw new Error(result.error);
    $("#import-dialog").close();
    if (await confirmDialog("import.confirm")) {
      apply(webapp.start(result.document, todayIso()));
      await saveNow();
    }
  } catch (error) {
    showFieldError("import-error", text("import.error", { grund: error.message }));
  } finally {
    setBusy(button, null);
    $("#import-pass").value = "";
  }
}

// ---------- Druckansicht -------------------------------------------------------
function renderReport() {
  if (webapp) $("#report").innerHTML = webapp.report_html();
}

function openPrint() {
  if (!webapp) return;
  renderReport();
  window.print();
}

// ---------- Ereignisse aus dem Python-Inhalt ---------------------------------
function fieldValue(element) {
  if (element.type === "checkbox") return element.checked;
  return element.value;
}

function onAppInput(event) {
  const element = event.target.closest("[data-field]");
  if (!element || !webapp) return;
  if (event.type === "input" && (element.type === "radio" || element.type === "checkbox")) return;
  if (event.type === "input" && element.dataset.commit === "change") return; // erst beim Verlassen prüfen
  apply(webapp.field(element.dataset.field, fieldValue(element), element.dataset.arg));
}

function focusById(id) {
  const target = id && document.getElementById(id);
  if (target && !target.disabled) target.focus();
}

function onAppClick(event) {
  if (event.target.closest("[data-js='print']")) {
    openPrint();
    return;
  }
  const element = event.target.closest("[data-action]");
  if (!element || !webapp) return;
  const focusTarget = element.dataset.focus;
  apply(webapp.action(element.dataset.action, element.dataset.arg));
  focusById(focusTarget);
}

function onAppKeydown(event) {
  // Enter in einzeiligen Feldern löst nie „Weiter“ aus; Listen-Felder nutzen data-enter-action.
  const element = event.target;
  if (event.key !== "Enter" || element.tagName !== "INPUT") return;
  event.preventDefault();
  if (element.dataset.enterAction && webapp) {
    const id = element.id;
    apply(webapp.action(element.dataset.enterAction, element.dataset.arg));
    focusById(id);
  } else if (element.dataset.enterNext) {
    focusById(element.dataset.enterNext);
  }
}

// ---------- Verdrahtung -------------------------------------------------------
function wire() {
  $("#start-button").addEventListener("click", () => showScreen("create"));
  $("#create-form").addEventListener("submit", onCreate);
  $("#unlock-form").addEventListener("submit", onUnlock);
  $("#reset-button").addEventListener("click", () => wipeAndReload("gate.reset.confirm"));

  const app = $("#app");
  app.addEventListener("click", onAppClick);
  $("#step").addEventListener("input", onAppInput);
  $("#step").addEventListener("change", onAppInput);
  $("#step").addEventListener("keydown", onAppKeydown);

  $("#menu-export").addEventListener("click", () => $("#export-dialog").showModal());
  $("#menu-import").addEventListener("click", () => $("#import-dialog").showModal());
  $("#menu-print").addEventListener("click", openPrint);
  // Strg+P und Browser-Menü drucken ebenfalls den Bericht (UX B1).
  window.addEventListener("beforeprint", renderReport);
  $("#menu-lock").addEventListener("click", async () => { await saveNow(); location.reload(); });
  $("#menu-delete").addEventListener("click", () => wipeAndReload("delete.confirm"));
  // Menü schließt nach jeder Auswahl und bei Escape.
  const menu = $("#app-menu");
  menu.addEventListener("click", (event) => { if (event.target.closest(".menu-item")) menu.open = false; });
  menu.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && menu.open) { menu.open = false; menu.querySelector("summary").focus(); }
  });
  $("#export-form").addEventListener("submit", onExport);
  $("#import-form").addEventListener("submit", onImport);
  for (const button of $$("[data-close]")) {
    button.addEventListener("click", () => button.closest("dialog").close());
  }
  document.addEventListener("visibilitychange", () => {
    if (document.visibilityState === "hidden" && saveTimer) saveNow();
  });
  setTimeout(() => {
    if (!webapp) $("#loading-slow").hidden = false;
  }, 15000);
}

await loadTexts();
wire();
showScreen(hasDocument() ? "unlock" : "start");
