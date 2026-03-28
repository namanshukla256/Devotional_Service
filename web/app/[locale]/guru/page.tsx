import type { Metadata } from "next";

import { GuruPage } from "@/components/guru/guru-page";

export const metadata: Metadata = {
  title: "Ask Guru",
  description: "Chat with the devotional assistant and review citation cards for grounded answers.",
  openGraph: {
    images: ["/og/guru.svg"],
  },
};

export default function Page() {
  return <GuruPage />;
}
