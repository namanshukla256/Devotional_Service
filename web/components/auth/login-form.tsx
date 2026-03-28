"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { useLocale, useTranslations } from "next-intl";
import { useRouter, useSearchParams } from "next/navigation";

import { useAuth } from "@/components/auth/auth-provider";
import { type AppLocale } from "@/i18n/routing";
import { localeHref } from "@/lib/navigation";
import { upsertProfile } from "@/lib/api";
import { getSupabaseBrowserClient } from "@/lib/supabase";

function normalizePhone(input: string) {
  const digits = input.replace(/\D/g, "");
  if (digits.startsWith("91") && digits.length === 12) {
    return `+${digits}`;
  }
  if (digits.length === 10) {
    return `+91${digits}`;
  }
  if (input.startsWith("+")) {
    return input;
  }
  return `+${digits}`;
}

export function LoginForm() {
  const locale = useLocale() as AppLocale;
  const t = useTranslations("auth");
  const router = useRouter();
  const searchParams = useSearchParams();
  const { isConfigured, isLoading, requestOtp, verifyOtp, user } = useAuth();
  const [phone, setPhone] = useState("+91 ");
  const [token, setToken] = useState("");
  const [step, setStep] = useState<"request" | "verify">("request");
  const [error, setError] = useState<string | null>(null);
  const [isSubmitting, setIsSubmitting] = useState(false);

  const returnTo = searchParams.get("returnTo") ?? localeHref(locale, "/guru");

  useEffect(() => {
    if (!isLoading && user) {
      router.replace(returnTo);
    }
  }, [isLoading, returnTo, router, user]);

  async function handleRequestOtp(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setIsSubmitting(true);
    setError(null);
    try {
      const normalizedPhone = normalizePhone(phone);
      await requestOtp(normalizedPhone);
      setPhone(normalizedPhone);
      setStep("verify");
    } catch (nextError) {
      setError(nextError instanceof Error ? nextError.message : t("genericError"));
    } finally {
      setIsSubmitting(false);
    }
  }

  async function handleVerifyOtp(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setIsSubmitting(true);
    setError(null);
    try {
      await verifyOtp(phone, token);
      const supabase = getSupabaseBrowserClient();
      const authUser = supabase ? (await supabase.auth.getUser()).data.user : null;
      await upsertProfile({
        userId: authUser?.id ?? phone,
        channelAddress: phone,
        displayName: authUser?.user_metadata?.full_name ?? null,
        preferredLanguage: locale,
      });
      router.replace(returnTo);
    } catch (nextError) {
      setError(nextError instanceof Error ? nextError.message : t("genericError"));
    } finally {
      setIsSubmitting(false);
    }
  }

  return (
    <div className="mx-auto max-w-3xl px-4 py-12 sm:px-6 lg:px-8">
      <div className="rounded-[2rem] border border-maroon/10 bg-white/90 p-8 shadow-glow sm:p-10">
        <Link href={localeHref(locale)} className="text-xs uppercase tracking-[0.24em] text-rose">
          {t("backHome")}
        </Link>
        <div className="mt-4 text-sm uppercase tracking-[0.28em] text-rose">{t("kicker")}</div>
        <h1 className="mt-3 font-display text-5xl text-maroon">{t("title")}</h1>
        <p className="mt-4 max-w-2xl text-sm leading-7 text-ink/75">{t("description")}</p>

        {!isConfigured ? (
          <div className="mt-8 rounded-[1.5rem] border border-maroon/10 bg-cream/90 p-5 text-sm leading-7 text-ink/70">
            {t("configurationDescription")}
          </div>
        ) : null}

        {step === "request" ? (
          <form onSubmit={handleRequestOtp} className="mt-8 space-y-5">
            <div>
              <label className="mb-2 block text-sm font-semibold text-maroon">{t("phoneLabel")}</label>
              <input
                value={phone}
                onChange={(event) => setPhone(event.target.value)}
                placeholder="+91 98765 43210"
                className="w-full rounded-[1.25rem] border border-maroon/15 bg-white px-4 py-3 text-sm text-ink outline-none transition focus:border-maroon/35"
              />
            </div>
            <button
              type="submit"
              disabled={!isConfigured || isSubmitting}
              className="rounded-full bg-maroon px-5 py-3 text-sm font-semibold text-white disabled:opacity-60"
            >
              {isSubmitting ? t("requestingOtp") : t("requestOtp")}
            </button>
          </form>
        ) : (
          <form onSubmit={handleVerifyOtp} className="mt-8 space-y-5">
            <div className="rounded-[1.25rem] border border-maroon/10 bg-cream/80 px-4 py-3 text-sm text-ink/75">{phone}</div>
            <div>
              <label className="mb-2 block text-sm font-semibold text-maroon">{t("otpLabel")}</label>
              <input
                inputMode="numeric"
                value={token}
                onChange={(event) => setToken(event.target.value)}
                placeholder="123456"
                className="w-full rounded-[1.25rem] border border-maroon/15 bg-white px-4 py-3 text-sm tracking-[0.3em] text-ink outline-none transition focus:border-maroon/35"
              />
            </div>
            <div className="flex flex-wrap gap-3">
              <button
                type="submit"
                disabled={isSubmitting}
                className="rounded-full bg-maroon px-5 py-3 text-sm font-semibold text-white disabled:opacity-60"
              >
                {isSubmitting ? t("verifyingOtp") : t("verifyOtp")}
              </button>
              <button
                type="button"
                onClick={() => setStep("request")}
                className="rounded-full border border-maroon/15 px-5 py-3 text-sm font-semibold text-maroon"
              >
                {t("changeNumber")}
              </button>
            </div>
          </form>
        )}

        {error ? <div className="mt-5 rounded-[1.25rem] bg-rose/10 px-4 py-3 text-sm text-rose">{error}</div> : null}
      </div>
    </div>
  );
}
