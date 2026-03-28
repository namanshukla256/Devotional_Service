import type { PanchangResponse } from "@/lib/api";

export function PanchangCard({
  panchang,
  title,
  festivalsLabel,
}: {
  panchang: PanchangResponse;
  title: string;
  festivalsLabel: string;
}) {
  return (
    <div className="section-ring overflow-hidden p-0">
      <div className="bg-gradient-to-r from-maroon to-rose px-6 py-6 text-cream sm:px-8">
        <div className="text-xs uppercase tracking-[0.24em] text-cream/70">{title}</div>
        <div className="mt-2 font-display text-4xl">{panchang.city.name_local}</div>
        <div className="mt-2 text-sm text-cream/80">
          {panchang.date} · {panchang.language.toUpperCase()}
        </div>
      </div>
      <div className="grid gap-4 px-6 py-6 sm:grid-cols-2 sm:px-8">
        <Field label="Tithi" value={panchang.tithi} />
        <Field label="Nakshatra" value={panchang.nakshatra} />
        <Field label="Yoga" value={panchang.yoga} />
        <Field label="Karana" value={panchang.karana} />
        <Field label="Sunrise" value={panchang.sunrise.slice(0, 5)} />
        <Field label="Sunset" value={panchang.sunset.slice(0, 5)} />
      </div>
      <div className="border-t border-maroon/10 px-6 py-6 sm:px-8">
        <div className="text-xs uppercase tracking-[0.24em] text-rose">{festivalsLabel}</div>
        <div className="mt-4 flex flex-wrap gap-2">
          {panchang.festivals.length ? (
            panchang.festivals.map((festival) => (
              <span
                key={festival}
                className="rounded-full border border-gold/35 bg-gold/10 px-3 py-1.5 text-xs font-medium uppercase tracking-[0.16em] text-maroon"
              >
                {festival}
              </span>
            ))
          ) : (
            <span className="text-sm text-ink/60">No festival markers for this date.</span>
          )}
        </div>
        <p className="mt-4 text-sm leading-7 text-ink/70">{panchang.summary_text}</p>
      </div>
    </div>
  );
}

function Field({ label, value }: { label: string; value: string }) {
  return (
    <div className="rounded-[1.5rem] border border-maroon/10 bg-white/80 p-4">
      <div className="text-xs uppercase tracking-[0.24em] text-rose">{label}</div>
      <div className="mt-2 font-display text-3xl text-maroon">{value}</div>
    </div>
  );
}
