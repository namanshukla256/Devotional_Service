import type { Citation } from "@/lib/api";
import { CitationCard } from "@/components/guru/citation-card";

export function MessageBubble({
  role,
  body,
  citations,
  sourcesLabel,
  suggestions,
}: {
  role: "user" | "assistant";
  body: string;
  citations?: Citation[];
  sourcesLabel?: string;
  suggestions?: string[];
}) {
  const isUser = role === "user";

  return (
    <div className={`flex ${isUser ? "justify-end" : "justify-start"}`}>
      <div
        className={`max-w-2xl rounded-[1.75rem] px-5 py-4 shadow-sm ${
          isUser ? "bg-maroon text-cream" : "border border-maroon/10 bg-white text-ink"
        }`}
      >
        <p className="text-sm leading-7">{body}</p>
        {!isUser && citations?.length ? (
          <details className="mt-4 rounded-[1rem] border border-maroon/10 bg-cream/55 p-4">
            <summary className="cursor-pointer text-sm font-semibold text-maroon">{sourcesLabel}</summary>
            <div className="mt-4 space-y-3">
              {citations.map((citation) => (
                <CitationCard key={`${citation.source_id}:${citation.citation_ref}`} citation={citation} label={sourcesLabel ?? "Sources"} />
              ))}
            </div>
          </details>
        ) : null}
        {!isUser && suggestions?.length ? (
          <div className="mt-4 flex flex-wrap gap-2">
            {suggestions.map((suggestion) => (
              <span
                key={suggestion}
                className="rounded-full border border-maroon/10 bg-maroon/5 px-3 py-1.5 text-xs uppercase tracking-[0.16em] text-rose"
              >
                {suggestion}
              </span>
            ))}
          </div>
        ) : null}
      </div>
    </div>
  );
}
