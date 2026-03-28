"use client";

import Link from "next/link";
import { useLocale, useTranslations } from "next-intl";

import { useAuth } from "@/components/auth/auth-provider";
import { type AppLocale } from "@/i18n/routing";
import { localeHref } from "@/lib/navigation";
import { LanguageSwitcher } from "@/components/ui/language-switcher";

export function SiteShell({
  children,
  showFooter = true,
}: {
  children: React.ReactNode;
  showFooter?: boolean;
}) {
  const locale = useLocale() as AppLocale;
  const t = useTranslations("nav");
  const footer = useTranslations("footer");
  const { user, signOut } = useAuth();

  return (
    <div className="min-h-screen bg-cream text-ink">
      <header className="sticky top-0 z-30 border-b border-maroon/10 bg-cream/85 backdrop-blur">
        <div className="mx-auto flex max-w-7xl items-center justify-between gap-4 px-4 py-4 sm:px-6 lg:px-8">
          <Link href={localeHref(locale)} className="group flex items-center gap-3">
            <div className="grid h-11 w-11 place-items-center rounded-2xl bg-maroon text-lg text-cream shadow-glow">
              ॐ
            </div>
            <div>
              <div className="font-display text-2xl leading-none text-maroon">Devotional</div>
              <div className="text-xs uppercase tracking-[0.28em] text-rose">{footer("tagline")}</div>
            </div>
          </Link>

          <nav className="hidden items-center gap-6 text-sm font-medium text-maroon md:flex">
            <Link href={localeHref(locale, "/panchang")} className="hover:text-rose">
              {t("panchang")}
            </Link>
            <Link href={localeHref(locale, "/guru")} className="hover:text-rose">
              {t("guru")}
            </Link>
            <Link href={localeHref(locale, "/reminders")} className="hover:text-rose">
              {t("reminders")}
            </Link>
          </nav>

          <div className="flex items-center gap-3">
            <LanguageSwitcher />
            {user ? (
              <button
                type="button"
                onClick={() => void signOut()}
                className="hidden rounded-full border border-maroon/15 px-4 py-2 text-sm text-maroon hover:bg-maroon/5 sm:inline-flex"
              >
                {t("signOut")}
              </button>
            ) : (
              <Link
                href={localeHref(locale, "/auth/login")}
                className="hidden rounded-full bg-maroon px-4 py-2 text-sm font-semibold text-white shadow-glow sm:inline-flex"
              >
                {t("login")}
              </Link>
            )}
          </div>
        </div>
      </header>

      <main>{children}</main>

      {showFooter ? (
        <footer className="border-t border-maroon/10 bg-white/70">
          <div className="mx-auto flex max-w-7xl flex-col gap-6 px-4 py-10 sm:px-6 lg:px-8">
            <div className="flex flex-col gap-4 sm:flex-row sm:items-end sm:justify-between">
              <div>
                <div className="font-display text-3xl text-maroon">Devotional</div>
                <p className="mt-2 max-w-xl text-sm text-ink/75">{footer("description")}</p>
              </div>
              <div className="flex flex-wrap gap-4 text-sm text-maroon">
                <Link href={localeHref(locale, "/panchang")}>{t("panchang")}</Link>
                <Link href={localeHref(locale, "/guru")}>{t("guru")}</Link>
                <Link href={localeHref(locale, "/reminders")}>{t("reminders")}</Link>
              </div>
            </div>
            <div className="flex flex-col gap-2 text-xs uppercase tracking-[0.2em] text-rose sm:flex-row sm:items-center sm:justify-between">
              <span>{footer("builtWithCare")}</span>
              <span>{footer("channels")}</span>
            </div>
          </div>
        </footer>
      ) : null}
    </div>
  );
}
