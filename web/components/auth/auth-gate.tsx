"use client";

import { useEffect } from "react";
import { useLocale, useTranslations } from "next-intl";
import { useRouter } from "next/navigation";

import { useAuth } from "@/components/auth/auth-provider";
import { type AppLocale } from "@/i18n/routing";
import { localeHref } from "@/lib/navigation";

export function AuthGate({
  children,
  returnTo,
}: {
  children: React.ReactNode;
  returnTo: string;
}) {
  const locale = useLocale() as AppLocale;
  const router = useRouter();
  const t = useTranslations("auth");
  const { user, isLoading, isConfigured } = useAuth();

  useEffect(() => {
    if (!isLoading && isConfigured && !user) {
      const next = localeHref(locale, `/auth/login?returnTo=${encodeURIComponent(localeHref(locale, returnTo))}`);
      router.replace(next);
    }
  }, [isConfigured, isLoading, locale, returnTo, router, user]);

  if (isLoading) {
    return (
      <div className="mx-auto max-w-3xl px-4 py-20 text-center text-sm text-ink/70 sm:px-6 lg:px-8">
        {t("loading")}
      </div>
    );
  }

  if (!isConfigured) {
    return (
      <div className="mx-auto max-w-3xl px-4 py-20 sm:px-6 lg:px-8">
        <div className="rounded-[2rem] border border-maroon/10 bg-white p-8 shadow-glow">
          <h1 className="font-display text-3xl text-maroon">{t("configurationTitle")}</h1>
          <p className="mt-3 text-sm leading-7 text-ink/75">{t("configurationDescription")}</p>
        </div>
      </div>
    );
  }

  if (!user) {
    return (
      <div className="mx-auto max-w-3xl px-4 py-20 text-center text-sm text-ink/70 sm:px-6 lg:px-8">
        {t("redirecting")}
      </div>
    );
  }

  return <>{children}</>;
}
