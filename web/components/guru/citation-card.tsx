import type { Citation } from "@/lib/api";

export function CitationCard({ citation, label }: { citation: Citation; label: string }) {
  return (
    <div className="rounded-[1.25rem] border border-gold/25 bg-cream/70 p-4">
      <div className="text-xs uppercase tracking-[0.2em] text-rose">{label}</div>
      <div className="mt-2 font-semibold text-maroon">{citation.title}</div>
      <div className="mt-1 text-xs uppercase tracking-[0.18em] text-rose">
        {citation.tradition} · {citation.citation_ref}
      </div>
      <p className="mt-3 text-sm leading-7 text-ink/75">{citation.excerpt}</p>
    </div>
  );
}
