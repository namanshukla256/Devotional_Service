import type { Metadata } from "next";

import { LoginForm } from "@/components/auth/login-form";
import { SiteShell } from "@/components/ui/site-shell";

export const metadata: Metadata = {
  title: "Phone OTP Login",
  description: "Sign in with your phone number to manage guru chat and daily reminder settings.",
  openGraph: {
    images: ["/og/home.svg"],
  },
};

export default function Page() {
  return (
    <SiteShell showFooter={false}>
      <LoginForm />
    </SiteShell>
  );
}
