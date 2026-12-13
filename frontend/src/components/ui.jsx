export const field = "w-full rounded border border-ink/30 bg-white px-3 py-2 focus:border-gold focus:outline-none focus:ring-2 focus:ring-gold";
export const primary = "rounded bg-ink px-4 py-2 text-gold transition hover:opacity-90 disabled:opacity-50";
export const secondary = "rounded border border-ink/40 px-4 py-2 transition hover:border-gold disabled:opacity-50";

export function Input({ label, ...props }) {
  return (
    <label className="block">
      <span className="font-mono text-xs uppercase">{label}</span>
      <input className={field} {...props} />
    </label>
  );
}

export const ErrorNote = ({ message }) =>
  message ? (
    <p role="alert" className="rounded border border-red-700 bg-red-50 px-3 py-2 text-red-800">
      {message}
    </p>
  ) : null;

export const Skeletons = () => (
  <div aria-label="Loading" className="grid gap-4 md:grid-cols-2">
    {[1, 2, 3, 4].map((n) => (
      <div key={n} className="h-36 animate-pulse rounded-lg bg-ink/10" />
    ))}
  </div>
);
