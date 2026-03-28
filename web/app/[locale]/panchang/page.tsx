import type { Metadata } from "next";

import { PanchangPage } from "@/components/panchang/panchang-page";

export const metadata: Metadata = {
  title: "Daily Panchang",
  description: "Search your city and view the latest devotional calendar card.",
  openGraph: {
    images: ["/og/panchang.svg"],
  },
};

export default function Page() {
  return <PanchangPage />;
}
