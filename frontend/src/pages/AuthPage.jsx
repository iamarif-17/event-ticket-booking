import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import { ErrorNote, Input, primary } from "../components/ui";
import { api, token } from "../lib/api";

export default function AuthPage({ mode, onSignedIn }) {
  const [form, setForm] = useState({ email: "", password: "" });
  const [error, setError] = useState("");
  const navigate = useNavigate();
  const registering = mode === "register";
  const set = (key) => (e) => setForm({ ...form, [key]: e.target.value });

  async function submit(e) {
    e.preventDefault();
    setError("");
    try {
      if (registering) await api("/auth/register", { method: "POST", body: form });
      const session = await api("/auth/login", { method: "POST", body: form });
      token.set(session.access_token);
      await onSignedIn();
      navigate("/");
    } catch (err) {
      setError(err.message);
    }
  }

  return (
    <form onSubmit={submit} className="mx-auto mt-12 max-w-sm space-y-4 rounded-lg border border-gold bg-white p-6">
      <h1 className="font-heading text-4xl font-bold">{registering ? "Create account" : "Sign in"}</h1>
      <Input label="Email" type="email" required value={form.email} onChange={set("email")} />
      <Input label="Password" type="password" required minLength={registering ? 8 : undefined} value={form.password} onChange={set("password")} />
      <ErrorNote message={error} />
      <button className={`${primary} w-full`}>{registering ? "Register" : "Sign in"}</button>
      <p className="text-center text-sm">
        <Link className="underline" to={registering ? "/login" : "/register"}>
          {registering ? "I already have an account" : "Create an account"}
        </Link>
      </p>
    </form>
  );
}
