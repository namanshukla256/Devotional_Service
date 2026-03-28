"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { useLocale, useTranslations } from "next-intl";

import { type AppLocale } from "@/i18n/routing";
import { localeHref } from "@/lib/navigation";
import { SiteShell } from "@/components/ui/site-shell";

type FeatureItem = {
  title: string;
  description: string;
};

type StepItem = {
  title: string;
  description: string;
};

type FaqItem = {
  question: string;
  answer: string;
};

export function LandingPage() {
  const locale = useLocale() as AppLocale;
  const t = useTranslations("landing");
  const features = t.raw("features.items") as FeatureItem[];
  const steps = t.raw("steps.items") as StepItem[];
  const faqs = t.raw("faq.items") as FaqItem[];
  const headlines = t.raw("hero.headlines") as string[];
  const [headlineIndex, setHeadlineIndex] = useState(0);

  useEffect(() => {
    const timer = window.setInterval(() => {
      setHeadlineIndex((current) => (current + 1) % headlines.length);
    }, 3200);

    return () => {
      window.clearInterval(timer);
    };
  }, [headlines.length]);

  return (
    <SiteShell>
      <section className="relative overflow-hidden">
        <div className="absolute inset-x-0 top-0 h-[32rem] bg-[radial-gradient(circle_at_top,rgba(243,138,46,0.28),transparent_52%)]" />
        <div className="mx-auto grid max-w-7xl gap-10 px-4 pb-16 pt-10 sm:px-6 lg:grid-cols-[1.15fr_0.85fr] lg:px-8 lg:pb-24 lg:pt-16">
          <div className="relative">
            <div className="inline-flex rounded-full border border-gold/40 bg-white/80 px-4 py-2 text-xs font-semibold uppercase tracking-[0.28em] text-rose shadow-sm">
              {t("hero.eyebrow")}
            </div>
            <h1 className="mt-6 max-w-3xl font-display text-5xl leading-[0.95] text-maroon sm:text-6xl lg:text-7xl">
              <span className="block min-h-[4.5rem] text-balance sm:min-h-[5.5rem]">{headlines[headlineIndex]}</span>
            </h1>
            <p className="mt-6 max-w-2xl text-lg leading-8 text-ink/75">{t("hero.subhead")}</p>
            <div className="mt-8 flex flex-wrap gap-4">
              <Link
                href={localeHref(locale, "/panchang")}
                className="rounded-full bg-maroon px-6 py-3 text-sm font-semibold text-white shadow-glow transition hover:-translate-y-0.5"
              >
                {t("hero.primaryCta")}
              </Link>
              <Link
                href={t("hero.whatsappHref")}
                className="rounded-full border border-maroon/20 bg-white px-6 py-3 text-sm font-semibold text-maroon transition hover:border-maroon/35"
              >
                {t("hero.secondaryCta")}
              </Link>
            </div>
            <div className="mt-10 grid gap-4 sm:grid-cols-3">
              <div className="rounded-[1.75rem] border border-maroon/10 bg-white/80 p-5">
                <div className="text-sm uppercase tracking-[0.22em] text-rose">{t("hero.stats.citiesLabel")}</div>
                <div className="mt-2 font-display text-3xl text-maroon">{t("hero.stats.citiesValue")}</div>
              </div>
              <div className="rounded-[1.75rem] border border-maroon/10 bg-white/80 p-5">
                <div className="text-sm uppercase tracking-[0.22em] text-rose">{t("hero.stats.languagesLabel")}</div>
                <div className="mt-2 font-display text-3xl text-maroon">{t("hero.stats.languagesValue")}</div>
              </div>
              <div className="rounded-[1.75rem] border border-maroon/10 bg-white/80 p-5">
                <div className="text-sm uppercase tracking-[0.22em] text-rose">{t("hero.stats.channelsLabel")}</div>
                <div className="mt-2 font-display text-3xl text-maroon">{t("hero.stats.channelsValue")}</div>
              </div>
            </div>
          </div>

          <div className="relative">
            <div className="grain-panel rounded-[2rem] border border-maroon/10 bg-white/90 p-6 shadow-glow">
              <div className="relative z-10">
                <div className="flex items-center justify-between text-xs uppercase tracking-[0.28em] text-rose">
                  <span>{t("demo.title")}</span>
                  <span>{t("demo.city")}</span>
                </div>
                <div className="mt-5 rounded-[1.75rem] bg-gradient-to-br from-maroon to-rose p-5 text-cream">
                  <div className="text-xs uppercase tracking-[0.24em] text-cream/70">{t("demo.panchangLabel")}</div>
                  <div className="mt-3 font-display text-3xl">{t("demo.tithi")}</div>
                  <div className="mt-4 grid grid-cols-2 gap-3 text-sm text-cream/85">
                    <div>
                      <div className="text-cream/55">{t("demo.sunriseLabel")}</div>
                      <div>{t("demo.sunriseValue")}</div>
                    </div>
                    <div>
                      <div className="text-cream/55">{t("demo.nakshatraLabel")}</div>
                      <div>{t("demo.nakshatraValue")}</div>
                    </div>
                  </div>
                </div>

                <div className="mt-5 rounded-[1.75rem] border border-gold/20 bg-cream/70 p-5">
                  <div className="text-xs uppercase tracking-[0.24em] text-rose">{t("demo.guruLabel")}</div>
                  <div className="mt-3 rounded-[1.5rem] bg-white p-4 text-sm leading-7 text-ink shadow-sm">
                    <div className="font-semibold text-maroon">{t("demo.question")}</div>
                    <p className="mt-3">{t("demo.answer")}</p>
                    <div className="mt-4 inline-flex rounded-full border border-gold/30 bg-gold/10 px-3 py-1 text-xs uppercase tracking-[0.2em] text-maroon">
                      {t("demo.citation")}
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <section className="mx-auto max-w-7xl px-4 py-6 sm:px-6 lg:px-8">
        <div className="section-ring px-6 py-10 sm:px-10">
          <div className="max-w-2xl">
            <div className="text-sm uppercase tracking-[0.28em] text-rose">{t("features.kicker")}</div>
            <h2 className="mt-3 font-display text-4xl text-maroon sm:text-5xl">{t("features.title")}</h2>
          </div>
          <div className="mt-8 grid gap-4 md:grid-cols-2 xl:grid-cols-4">
            {features.map((feature, index) => (
              <div key={feature.title} className="rounded-[1.75rem] border border-maroon/10 bg-white/90 p-6">
                <div className="inline-flex h-12 w-12 items-center justify-center rounded-2xl bg-maroon text-xl text-cream">
                  {["🌅", "🙏", "🔔", "🌐"][index]}
                </div>
                <div className="mt-5 font-display text-3xl text-maroon">{feature.title}</div>
                <p className="mt-3 text-sm leading-7 text-ink/75">{feature.description}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      <section className="mx-auto max-w-7xl px-4 py-6 sm:px-6 lg:px-8">
        <div className="grid gap-6 lg:grid-cols-[0.95fr_1.05fr]">
          <div className="section-ring p-8 sm:p-10">
            <div className="text-sm uppercase tracking-[0.28em] text-rose">{t("steps.kicker")}</div>
            <h2 className="mt-3 font-display text-4xl text-maroon">{t("steps.title")}</h2>
            <div className="mt-8 space-y-4">
              {steps.map((step, index) => (
                <div key={step.title} className="rounded-[1.5rem] border border-maroon/10 bg-white/85 p-5">
                  <div className="text-xs uppercase tracking-[0.28em] text-rose">
                    {t("steps.stepLabel")} {index + 1}
                  </div>
                  <div className="mt-2 font-display text-3xl text-maroon">{step.title}</div>
                  <p className="mt-2 text-sm leading-7 text-ink/75">{step.description}</p>
                </div>
              ))}
            </div>
          </div>

          <div className="section-ring p-8 sm:p-10">
            <div className="text-sm uppercase tracking-[0.28em] text-rose">{t("whatsapp.kicker")}</div>
            <h2 className="mt-3 font-display text-4xl text-maroon">{t("whatsapp.title")}</h2>
            <p className="mt-4 max-w-2xl text-sm leading-7 text-ink/75">{t("whatsapp.description")}</p>
            <div className="mt-8 grid gap-4 sm:grid-cols-[0.7fr_1.3fr]">
              <div className="grid aspect-square place-items-center rounded-[1.75rem] border border-maroon/10 bg-gradient-to-br from-cream to-gold/20 p-6 text-center">
                <div>
                  <div className="font-display text-5xl text-maroon">ॐ</div>
                  <div className="mt-3 text-xs uppercase tracking-[0.24em] text-rose">{t("whatsapp.qrLabel")}</div>
                </div>
              </div>
              <div className="rounded-[1.75rem] border border-maroon/10 bg-white/90 p-6">
                <div className="text-xs uppercase tracking-[0.24em] text-rose">{t("whatsapp.phoneLabel")}</div>
                <div className="mt-2 font-display text-4xl text-maroon">{t("whatsapp.phoneValue")}</div>
                <p className="mt-4 text-sm leading-7 text-ink/75">{t("whatsapp.phoneDescription")}</p>
                <div className="mt-6 flex flex-wrap gap-3">
                  <Link
                    href={t("hero.whatsappHref")}
                    className="rounded-full bg-maroon px-5 py-3 text-sm font-semibold text-white"
                  >
                    {t("whatsapp.primaryCta")}
                  </Link>
                  <Link
                    href={localeHref(locale, "/guru")}
                    className="rounded-full border border-maroon/15 px-5 py-3 text-sm font-semibold text-maroon"
                  >
                    {t("whatsapp.secondaryCta")}
                  </Link>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <section className="mx-auto max-w-7xl px-4 py-6 sm:px-6 lg:px-8">
        <div className="section-ring p-8 sm:p-10">
          <div className="text-sm uppercase tracking-[0.28em] text-rose">{t("faq.kicker")}</div>
          <h2 className="mt-3 font-display text-4xl text-maroon">{t("faq.title")}</h2>
          <div className="mt-8 grid gap-4 md:grid-cols-2">
            {faqs.map((faq) => (
              <details key={faq.question} className="rounded-[1.5rem] border border-maroon/10 bg-white/90 p-5">
                <summary className="cursor-pointer list-none font-semibold text-maroon">{faq.question}</summary>
                <p className="mt-3 text-sm leading-7 text-ink/75">{faq.answer}</p>
              </details>
            ))}
          </div>
        </div>
      </section>
    </SiteShell>
  );
}
