"use client";

import { useTransition } from "react";
import { useLocale, useTranslations } from "next-intl";
import { usePathname, useRouter, useSearchParams } from "next/navigation";

import { type AppLocale } from "@/i18n/routing";
import { replaceLocaleInPath } from "@/lib/navigation";

export function LanguageSwitcher() {
  const t = useTranslations("shared");
  const locale = useLocale() as AppLocale;
  const pathname = usePathname();
  const router = useRouter();
  const searchParams = useSearchParams();
  const [isPending, startTransition] = useTransition();

  function onSelect(nextLocale: AppLocale) {
    const nextPath = replaceLocaleInPath(pathname, nextLocale);
    const query = searchParams.toString();
    startTransition(() => {
      router.replace(query ? `${nextPath}?${query}` : nextPath);
    });
  }

  return (
    <div className="inline-flex items-center gap-1 rounded-full border border-maroon/15 bg-white/80 p-1 text-xs shadow-sm backdrop-blur">
      {(["en", "hi", "gu"] as const).map((option) => (
        <button
          key={option}
          type="button"
          onClick={() => onSelect(option)}
          disabled={isPending}
          aria-label={`${t("language")} ${option}`}
          className={`rounded-full px-3 py-1.5 transition ${
            locale === option ? "bg-maroon text-white" : "text-maroon hover:bg-maroon/5"
          }`}
        >
          {option === "en" ? "EN" : option === "hi" ? "हिं" : "ગુ"}
        </button>
      ))}
    </div>
  );
}
