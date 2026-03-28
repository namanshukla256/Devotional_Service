"use client";

import { useState } from "react";
import { useLocale, useTranslations } from "next-intl";
import { useMutation } from "@tanstack/react-query";

import { useAuth } from "@/components/auth/auth-provider";
import { AuthGate } from "@/components/auth/auth-gate";
import { MessageBubble } from "@/components/guru/message-bubble";
import { type AppLocale } from "@/i18n/routing";
import { askGuru, type Citation } from "@/lib/api";
import { SiteShell } from "@/components/ui/site-shell";

type ChatMessage = {
  id: string;
  role: "user" | "assistant";
  body: string;
  citations?: Citation[];
  suggestions?: string[];
};

export function GuruPage() {
  return (
    <SiteShell>
      <AuthGate returnTo="/guru">
        <GuruConsole />
      </AuthGate>
    </SiteShell>
  );
}

function GuruConsole() {
  const locale = useLocale() as AppLocale;
  const t = useTranslations("guru");
  const { user } = useAuth();
  const [input, setInput] = useState("");
  const [sessionId] = useState(() =>
    typeof crypto !== "undefined" && "randomUUID" in crypto ? crypto.randomUUID() : `session-${Date.now()}`,
  );
  const [messages, setMessages] = useState<ChatMessage[]>([
    {
      id: "intro",
      role: "assistant",
      body: t("intro"),
    },
  ]);

  const guruMutation = useMutation({
    mutationFn: (query: string) =>
      askGuru({
        query,
        language: locale,
        userId: user?.id ?? "anonymous-web-user",
        channelAddress: user?.phone ?? user?.id ?? "anonymous-web-user",
        sessionId,
      }),
    onSuccess: (response) => {
      setMessages((current) => [
        ...current,
        {
          id: response.audit_id,
          role: "assistant",
          body: response.answer_text,
          citations: response.citations,
          suggestions: response.follow_up_suggestions,
        },
      ]);
    },
  });

  async function onSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const trimmed = input.trim();
    if (!trimmed) {
      return;
    }

    setMessages((current) => [
      ...current,
      {
        id: `user-${current.length}`,
        role: "user",
        body: trimmed,
      },
    ]);
    setInput("");
    await guruMutation.mutateAsync(trimmed);
  }

  return (
    <section className="mx-auto max-w-5xl px-4 py-12 sm:px-6 lg:px-8">
      <div className="section-ring p-8 sm:p-10">
        <div className="text-sm uppercase tracking-[0.28em] text-rose">{t("kicker")}</div>
        <h1 className="mt-3 font-display text-5xl text-maroon">{t("title")}</h1>
        <p className="mt-4 max-w-2xl text-sm leading-7 text-ink/75">{t("description")}</p>

        <div className="mt-8 space-y-5">
          {messages.map((message) => (
            <MessageBubble
              key={message.id}
              role={message.role}
              body={message.body}
              citations={message.citations}
              sourcesLabel={t("sources")}
              suggestions={message.suggestions}
            />
          ))}
          {guruMutation.isPending ? (
            <div className="flex justify-start">
              <div className="rounded-[1.75rem] border border-maroon/10 bg-white px-5 py-4 text-sm text-ink/70">
                {t("loading")}
              </div>
            </div>
          ) : null}
        </div>

        <form onSubmit={onSubmit} className="mt-8">
          <label htmlFor="guru-query" className="sr-only">
            {t("placeholder")}
          </label>
          <div className="rounded-[1.75rem] border border-maroon/10 bg-white p-3 shadow-sm">
            <textarea
              id="guru-query"
              value={input}
              onChange={(event) => setInput(event.target.value)}
              placeholder={t("placeholder")}
              rows={4}
              className="w-full resize-none rounded-[1.25rem] border-0 bg-transparent px-3 py-2 text-sm leading-7 text-ink outline-none"
            />
            <div className="flex items-center justify-between border-t border-maroon/10 px-3 pt-3">
              <div className="text-xs uppercase tracking-[0.18em] text-rose">{t("citationPromise")}</div>
              <button
                type="submit"
                disabled={guruMutation.isPending}
                className="rounded-full bg-maroon px-5 py-2.5 text-sm font-semibold text-white disabled:opacity-60"
              >
                {t("send")}
              </button>
            </div>
          </div>
        </form>
      </div>
    </section>
  );
}
