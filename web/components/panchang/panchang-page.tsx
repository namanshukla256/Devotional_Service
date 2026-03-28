"use client";

import Link from "next/link";
import { useState } from "react";
import { useLocale, useTranslations } from "next-intl";
import { usePathname, useRouter, useSearchParams } from "next/navigation";
import { useQuery } from "@tanstack/react-query";

import { getPanchang, type City } from "@/lib/api";
import { type AppLocale } from "@/i18n/routing";
import { localeHref } from "@/lib/navigation";
import { SiteShell } from "@/components/ui/site-shell";
import { CityAutocomplete } from "@/components/panchang/city-autocomplete";
import { PanchangCard } from "@/components/panchang/panchang-card";

function todayDate() {
  return new Date().toISOString().slice(0, 10);
}

export function PanchangPage() {
  const locale = useLocale() as AppLocale;
  const t = useTranslations("panchang");
  const router = useRouter();
  const pathname = usePathname();
  const searchParams = useSearchParams();
  const [cityQuery, setCityQuery] = useState(searchParams.get("city_id") ?? "mumbai");
  const [cityId, setCityId] = useState(searchParams.get("city_id") ?? "mumbai");
  const [selectedDate, setSelectedDate] = useState(searchParams.get("date") ?? todayDate());

  const panchangQuery = useQuery({
    queryKey: ["panchang", cityId, locale, selectedDate],
    queryFn: () => getPanchang(cityId, locale, selectedDate),
    enabled: Boolean(cityId),
  });

  function syncUrl(nextCityId: string, nextDate: string) {
    const params = new URLSearchParams(searchParams.toString());
    params.set("city_id", nextCityId);
    params.set("date", nextDate);
    router.replace(`${pathname}?${params.toString()}`);
  }

  function onCitySelect(city: City) {
    setCityId(city.city_id);
    setCityQuery(`${city.name_local} · ${city.name_en}`);
    syncUrl(city.city_id, selectedDate);
  }

  function onDateChange(nextDate: string) {
    setSelectedDate(nextDate);
    syncUrl(cityId, nextDate);
  }

  return (
    <SiteShell>
      <section className="mx-auto max-w-7xl px-4 py-12 sm:px-6 lg:px-8">
        <div className="grid gap-6 lg:grid-cols-[0.38fr_0.62fr]">
          <div className="section-ring p-8">
            <div className="text-sm uppercase tracking-[0.28em] text-rose">{t("kicker")}</div>
            <h1 className="mt-3 font-display text-5xl text-maroon">{t("title")}</h1>
            <p className="mt-4 text-sm leading-7 text-ink/75">{t("description")}</p>
            <div className="mt-8 space-y-5">
              <CityAutocomplete
                label={t("cityLabel")}
                placeholder={t("cityPlaceholder")}
                query={cityQuery}
                onQueryChange={setCityQuery}
                onSelect={onCitySelect}
              />
              <div>
                <label className="mb-2 block text-sm font-semibold text-maroon">{t("dateLabel")}</label>
                <input
                  type="date"
                  value={selectedDate}
                  onChange={(event) => onDateChange(event.target.value)}
                  className="w-full rounded-[1.25rem] border border-maroon/15 bg-white px-4 py-3 text-sm text-ink outline-none transition focus:border-maroon/35"
                />
              </div>
              <div className="rounded-[1.5rem] border border-maroon/10 bg-white/85 p-4 text-sm leading-7 text-ink/70">
                {t("shareHint")}
              </div>
              <Link
                href={localeHref(locale, "/reminders")}
                className="inline-flex rounded-full bg-maroon px-5 py-3 text-sm font-semibold text-white"
              >
                {t("subscribeCta")}
              </Link>
            </div>
          </div>

          <div>
            {panchangQuery.isLoading ? (
              <div className="section-ring p-8 text-sm text-ink/70">{t("loading")}</div>
            ) : panchangQuery.data ? (
              <PanchangCard
                panchang={panchangQuery.data}
                title={t("cardTitle")}
                festivalsLabel={t("festivalsLabel")}
              />
            ) : (
              <div className="section-ring p-8 text-sm text-ink/70">{t("emptyState")}</div>
            )}
          </div>
        </div>
      </section>
    </SiteShell>
  );
}
