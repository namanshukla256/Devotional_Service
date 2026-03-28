import type { Metadata } from "next";
import {
  Cormorant_Garamond,
  Manrope,
  Noto_Sans_Devanagari,
  Noto_Sans_Gujarati,
} from "next/font/google";
import { NextIntlClientProvider } from "next-intl";
import { notFound } from "next/navigation";

import "@/styles/globals.css";
import { AppProviders } from "@/components/providers";
import { alternateLocaleMap } from "@/lib/navigation";
import { locales, type AppLocale } from "@/i18n/routing";

const manrope = Manrope({
  subsets: ["latin"],
  variable: "--font-manrope",
});

const cormorant = Cormorant_Garamond({
  subsets: ["latin"],
  variable: "--font-cormorant",
  weight: ["400", "500", "600", "700"],
});

const notoDevanagari = Noto_Sans_Devanagari({
  subsets: ["devanagari"],
  variable: "--font-noto-devanagari",
  weight: ["400", "500", "600", "700"],
});

const notoGujarati = Noto_Sans_Gujarati({
  subsets: ["gujarati"],
  variable: "--font-noto-gujarati",
  weight: ["400", "500", "600", "700"],
});

export const metadata: Metadata = {
  metadataBase: new URL("https://devotional.example"),
  title: {
    default: "Devotional Assistant",
    template: "%s | Devotional Assistant",
  },
  description: "India-first devotional assistant for panchang, AI guru Q&A, and WhatsApp reminders.",
  manifest: "/manifest.webmanifest",
  openGraph: {
    title: "Devotional Assistant",
    description: "Panchang, grounded guru answers, and devotional reminders in Hindi, English, and Gujarati.",
    images: ["/og/home.svg"],
  },
  twitter: {
    card: "summary_large_image",
    title: "Devotional Assistant",
    description: "Panchang, grounded guru answers, and devotional reminders.",
    images: ["/og/home.svg"],
  },
  alternates: {
    languages: alternateLocaleMap(),
  },
  icons: {
    icon: "/icons/icon-192.svg",
    shortcut: "/icons/icon-192.svg",
    apple: "/icons/icon-192.svg",
  },
};

export function generateStaticParams() {
  return locales.map((locale) => ({ locale }));
}

export default async function LocaleLayout({
  children,
  params,
}: {
  children: React.ReactNode;
  params: { locale: string };
}) {
  if (!locales.includes(params.locale as AppLocale)) {
    notFound();
  }

  const locale = params.locale as AppLocale;
  const messages = (await import(`../../messages/${locale}.json`)).default;

  return (
    <html
      lang={locale}
      className={`${manrope.variable} ${cormorant.variable} ${notoDevanagari.variable} ${notoGujarati.variable}`}
    >
      <body className="font-sans text-ink antialiased">
        <NextIntlClientProvider locale={locale} messages={messages}>
          <AppProviders>{children}</AppProviders>
        </NextIntlClientProvider>
      </body>
    </html>
  );
}
