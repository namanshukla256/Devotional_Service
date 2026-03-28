import type { Metadata } from "next";

import { LandingPage } from "@/components/landing/landing-page";

export const metadata: Metadata = {
  title: "Panchang, Guru Q&A, and Reminders",
  description: "Consumer landing page for devotional guidance across web, WhatsApp, and phone.",
  openGraph: {
    images: ["/og/home.svg"],
  },
};

export default function HomePage() {
  return <LandingPage />;
}
