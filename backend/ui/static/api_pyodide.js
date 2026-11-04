"use strict";

// API client for GitHub Pages: runs the project's own Python (backend.ui.api) in the browser with Pyodide.
const PYODIDE_URL = "https://cdn.jsdelivr.net/pyodide/v0.27.7/full/";
const PYTHON_FILES_URL = "py/";
const MANIFEST_URL = "manifest.json";
const PYTHON_ROOT = "/home/pyodide/";   // where the package is written inside Pyodide (absolute: mkdirTree needs it)

function setStatus(message) {
  const element = document.getElementById("status");
  element.hidden = !message;
  element.textContent = message || "";
}

function loadPyodideScript() {
  return new Promise((resolve, reject) => {
    const script = document.createElement("script");
    script.src = `${PYODIDE_URL}pyodide.js`;
    script.onload = resolve;
    script.onerror = () => reject(new Error("Could not download Pyodide (are you offline?)"));
    document.head.appendChild(script);
  });
}

async function copyPythonFilesIntoPyodide(pyodide) {
  const manifest = await (await fetch(MANIFEST_URL)).json();
  for (const path of manifest) {
    const text = await (await fetch(PYTHON_FILES_URL + path)).text();
    const destination = PYTHON_ROOT + path;
    pyodide.FS.mkdirTree(destination.slice(0, destination.lastIndexOf("/")));
    pyodide.FS.writeFile(destination, text);
  }
  pyodide.runPython(`import sys\nsys.path.insert(0, "${PYTHON_ROOT}")`);
}

async function startPython() {
  try {
    setStatus("Loading the calculator engine (first visit takes a few seconds)…");
    await loadPyodideScript();
    const pyodide = await loadPyodide({ indexURL: PYODIDE_URL });
    await pyodide.loadPackage(["numpy", "pandas"]);
    await copyPythonFilesIntoPyodide(pyodide);
    const api = pyodide.pyimport("backend.ui.api");
    setStatus("");
    return api;
  } catch (error) {
    setStatus(`Failed to start the calculator engine: ${error.message}`);
    throw error;
  }
}

const pythonApi = startPython();

async function callApi(path, params = {}) {
  const query = Object.fromEntries(Object.entries(params).filter(([, value]) => value !== ""));
  const api = await pythonApi;
  const { status, body } = JSON.parse(api.dispatch_json(path, JSON.stringify(query)));
  if (status !== 200) throw new Error(body.error);
  return body;
}
