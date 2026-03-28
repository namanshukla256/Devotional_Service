import { routing, type AppLocale } from "@/i18n/routing";

export function localeHref(locale: AppLocale, path = "/"): string {
  if (path === "/") {
    return `/${locale}`;
  }

  return `/${locale}${path.startsWith("/") ? path : `/${path}`}`;
}

export function replaceLocaleInPath(pathname: string, locale: AppLocale): string {
  const stripped = pathname.replace(/^\/(en|hi|gu)(?=\/|$)/, "") || "/";
  return localeHref(locale, stripped);
}

export function alternateLocaleMap(path = "/"): Record<AppLocale, string> {
  return Object.fromEntries(
    routing.locales.map((locale) => [locale, localeHref(locale, path)]),
  ) as Record<AppLocale, string>;
}
