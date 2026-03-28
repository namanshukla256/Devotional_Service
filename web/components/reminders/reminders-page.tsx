"use client";

import { useEffect, useState } from "react";
import { useLocale, useTranslations } from "next-intl";
import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";

import { type AppLocale } from "@/i18n/routing";
import {
  getProfile,
  getReminderSubscription,
  subscribeReminder,
  type City,
  type LanguageCode,
  unsubscribeReminder,
} from "@/lib/api";
import { useAuth } from "@/components/auth/auth-provider";
import { AuthGate } from "@/components/auth/auth-gate";
import { ReminderForm } from "@/components/reminders/reminder-form";
import { SubscriptionCard } from "@/components/reminders/subscription-card";
import { SiteShell } from "@/components/ui/site-shell";

export function RemindersPage() {
  return (
    <SiteShell>
      <AuthGate returnTo="/reminders">
        <RemindersConsole />
      </AuthGate>
    </SiteShell>
  );
}

function RemindersConsole() {
  const locale = useLocale() as AppLocale;
  const t = useTranslations("reminders");
  const { user } = useAuth();
  const queryClient = useQueryClient();
  const [cityQuery, setCityQuery] = useState("");
  const [cityId, setCityId] = useState("");
  const [timeValue, setTimeValue] = useState("06:30");
  const [phoneNumber, setPhoneNumber] = useState(user?.phone ?? "");
  const [language, setLanguage] = useState<LanguageCode>(locale);
  const [hasHydrated, setHasHydrated] = useState(false);

  const profileQuery = useQuery({
    queryKey: ["profile", user?.id],
    queryFn: () => getProfile(user?.id ?? ""),
    enabled: Boolean(user?.id),
  });
  const subscriptionQuery = useQuery({
    queryKey: ["reminder-subscription", user?.id],
    queryFn: () => getReminderSubscription(user?.id ?? ""),
    enabled: Boolean(user?.id),
  });

  useEffect(() => {
    if (hasHydrated || profileQuery.isPending || subscriptionQuery.isPending) {
      return;
    }

    const activeProfile = profileQuery.data;
    const activeSubscription = subscriptionQuery.data;
    if (user?.phone) {
      setPhoneNumber(user.phone);
    }
    if (activeProfile?.city_id) {
      setCityId(activeProfile.city_id);
      setCityQuery(activeProfile.city_id);
    }
    if (activeProfile?.preferred_language) {
      setLanguage(activeProfile.preferred_language);
    }
    if (activeSubscription) {
      setCityId(activeSubscription.city_id);
      setCityQuery(activeSubscription.city_id);
      setTimeValue(activeSubscription.local_send_time.slice(0, 5));
      setPhoneNumber(activeSubscription.channel_address);
      setLanguage(activeSubscription.language);
    }
    setHasHydrated(true);
  }, [
    hasHydrated,
    profileQuery.data,
    profileQuery.isPending,
    subscriptionQuery.data,
    subscriptionQuery.isPending,
    user?.phone,
  ]);

  const subscribeMutation = useMutation({
    mutationFn: () =>
      subscribeReminder({
        userId: user?.id ?? "",
        phoneNumber,
        localSendTime: `${timeValue}:00`,
        language,
        cityId,
      }),
    onSuccess: async () => {
      await queryClient.invalidateQueries({ queryKey: ["reminder-subscription", user?.id] });
    },
  });

  const unsubscribeMutation = useMutation({
    mutationFn: () => unsubscribeReminder(user?.id ?? ""),
    onSuccess: async () => {
      await queryClient.invalidateQueries({ queryKey: ["reminder-subscription", user?.id] });
    },
  });

  function onCitySelect(city: City) {
    setCityId(city.city_id);
    setCityQuery(`${city.name_local} · ${city.name_en}`);
  }

  async function onSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    if (!cityId || !phoneNumber.trim()) {
      return;
    }
    await subscribeMutation.mutateAsync();
  }

  return (
    <section className="mx-auto max-w-6xl px-4 py-12 sm:px-6 lg:px-8">
      <div className="mb-8">
        <div className="text-sm uppercase tracking-[0.28em] text-rose">{t("kicker")}</div>
        <h1 className="mt-3 font-display text-5xl text-maroon">{t("title")}</h1>
        <p className="mt-4 max-w-3xl text-sm leading-7 text-ink/75">{t("description")}</p>
      </div>
      <div className="grid gap-6 lg:grid-cols-[0.95fr_1.05fr]">
        <ReminderForm
          title={t("form.kicker")}
          description={t("form.title")}
          cityLabel={t("form.cityLabel")}
          cityPlaceholder={t("form.cityPlaceholder")}
          timeLabel={t("form.timeLabel")}
          phoneLabel={t("form.phoneLabel")}
          submitLabel={subscribeMutation.isPending ? t("form.submitting") : t("form.submit")}
          languageLabel={t("form.languageLabel")}
          note={t("form.note")}
          cityQuery={cityQuery}
          onCityQueryChange={setCityQuery}
          onCitySelect={onCitySelect}
          phoneNumber={phoneNumber}
          onPhoneNumberChange={setPhoneNumber}
          selectedTime={timeValue}
          onSelectedTimeChange={setTimeValue}
          selectedLanguage={language}
          onSelectedLanguageChange={setLanguage}
          onSubmit={onSubmit}
        />

        <div className="space-y-4">
          {subscriptionQuery.isPending ? (
            <div className="rounded-[1.75rem] border border-maroon/10 bg-white/75 p-8 text-sm leading-7 text-ink/70">
              {t("active.loading")}
            </div>
          ) : subscriptionQuery.data ? (
            <SubscriptionCard
              subscription={subscriptionQuery.data}
              title={t("active.kicker")}
              description={t("active.title")}
              unsubscribeLabel={unsubscribeMutation.isPending ? t("active.unsubscribing") : t("active.unsubscribe")}
              onUnsubscribe={() => void unsubscribeMutation.mutateAsync()}
            />
          ) : (
            <div className="rounded-[1.75rem] border border-dashed border-maroon/20 bg-white/75 p-8 text-sm leading-7 text-ink/70">
              {t("active.empty")}
            </div>
          )}

          <div className="rounded-[1.75rem] border border-maroon/10 bg-gradient-to-br from-maroon to-rose p-6 text-cream shadow-glow">
            <div className="text-xs uppercase tracking-[0.24em] text-cream/70">{t("delivery.kicker")}</div>
            <div className="mt-2 font-display text-3xl">{t("delivery.title")}</div>
            <p className="mt-4 text-sm leading-7 text-cream/85">{t("delivery.description")}</p>
          </div>
        </div>
      </div>
    </section>
  );
}
