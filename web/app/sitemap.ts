import type { MetadataRoute } from "next";

import { locales } from "@/i18n/routing";

export default function sitemap(): MetadataRoute.Sitemap {
  const baseUrl = "https://devotional.example";
  const routes = ["", "/panchang", "/guru", "/reminders", "/auth/login"];

  return locales.flatMap((locale) =>
    routes.map((route) => ({
      url: `${baseUrl}/${locale}${route}`,
      changeFrequency: route === "" ? "weekly" : "daily",
      priority: route === "" ? 1 : 0.7,
    })),
  );
}
