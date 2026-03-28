import { getRequestConfig } from "next-intl/server";

import { locales, routing } from "@/i18n/routing";

export default getRequestConfig(async ({ locale }) => {
  const activeLocale = locales.includes(locale as (typeof locales)[number])
    ? (locale as (typeof locales)[number])
    : routing.defaultLocale;

  return {
    locale: activeLocale,
    messages: (await import(`../messages/${activeLocale}.json`)).default,
  };
});
