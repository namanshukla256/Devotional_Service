import type { Metadata } from "next";

import { RemindersPage } from "@/components/reminders/reminders-page";

export const metadata: Metadata = {
  title: "Manage Reminders",
  description: "Set your city, time, and language for daily devotional WhatsApp reminders.",
  openGraph: {
    images: ["/og/reminders.svg"],
  },
};

export default function Page() {
  return <RemindersPage />;
}
