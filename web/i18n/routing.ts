export const locales = ["en", "hi", "gu"] as const;
export type AppLocale = (typeof locales)[number];

export const routing = {
  locales,
  defaultLocale: "hi" as AppLocale,
};
