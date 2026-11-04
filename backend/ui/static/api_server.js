"use strict";

// API client for the local server (python -m backend.main ui): plain HTTP requests.
async function callApi(path, params = {}) {
  const query = new URLSearchParams(Object.entries(params).filter(([, value]) => value !== ""));
  const response = await fetch(`${path}?${query}`);
  const data = await response.json();
  if (!response.ok) throw new Error(data.error);
  return data;
}
