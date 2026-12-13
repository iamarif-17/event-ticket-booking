import { errorMessage } from "./rules";

// localStorage is simple but readable by any injected script; an httpOnly
// cookie would be the hardened choice.
export const token = {
  get: () => localStorage.getItem("token"),
  set: (value) => localStorage.setItem("token", value),
  clear: () => localStorage.removeItem("token"),
};

export async function api(path, { method = "GET", body } = {}) {
  const headers = {};
  if (body) headers["Content-Type"] = "application/json";
  if (token.get()) headers.Authorization = `Bearer ${token.get()}`;

  const response = await fetch(`/api${path}`, {
    method,
    headers,
    body: body && JSON.stringify(body),
  });
  if (response.status === 204) return null;
  const data = await response.json().catch(() => ({}));
  if (response.ok) return data;

  if (response.status === 401 && !path.startsWith("/auth/login")) {
    token.clear();
    window.location.assign("/login");
  }
  throw new Error(errorMessage(data.detail));
}
