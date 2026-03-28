export type LanguageCode = "en" | "hi" | "gu";

export type City = {
  city_id: string;
  name_en: string;
  name_local: string;
  state: string;
  timezone: string;
};

export type PanchangResponse = {
  city: City;
  language: LanguageCode;
  date: string;
  tithi: string;
  nakshatra: string;
  yoga: string;
  karana: string;
  sunrise: string;
  sunset: string;
  festivals: string[];
  provider_name: string;
  generated_at: string;
  summary_text: string;
  cache_hit: boolean;
};

export type Citation = {
  source_id: string;
  title: string;
  tradition: string;
  source_type: string;
  citation_ref: string;
  excerpt: string;
};

export type GuruAnswerResponse = {
  audit_id: string;
  session_id: string;
  query_type: string;
  answer_text: string;
  citations: Citation[];
  confidence_score: number;
  safety_flags: string[];
  refusal_reason: string | null;
  follow_up_suggestions: string[];
};

export type ReminderSubscription = {
  subscription_id: string;
  user_id: string;
  channel_type: "whatsapp" | "phone" | "web";
  channel_address: string;
  local_send_time: string;
  language: LanguageCode;
  city_id: string;
  timezone: string;
  is_active: boolean;
};

export type Profile = {
  user_id: string;
  channel_type: "whatsapp" | "phone" | "web";
  channel_address: string;
  display_name: string | null;
  preferred_language: LanguageCode;
  city_id: string | null;
  reminder_opt_in: boolean;
  timezone: string;
};

type GuruAnswerInput = {
  query: string;
  language: LanguageCode;
  userId: string;
  channelAddress: string;
  sessionId: string;
};

type ProfileUpsertInput = {
  userId: string;
  channelAddress: string;
  displayName?: string | null;
  preferredLanguage: LanguageCode;
  cityId?: string | null;
};

type ReminderSubscribeInput = {
  userId: string;
  phoneNumber: string;
  localSendTime: string;
  language: LanguageCode;
  cityId: string;
  timezone?: string;
};

const API_BASE = process.env.NEXT_PUBLIC_API_URL ?? "http://127.0.0.1:8000";

async function fetchJson<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE}${path}`, {
    ...init,
    headers: {
      "Content-Type": "application/json",
      ...(init?.headers ?? {}),
    },
    cache: "no-store",
  });

  if (!response.ok) {
    const detail = await response.text();
    throw new Error(detail || `Request failed for ${path}`);
  }

  return (await response.json()) as T;
}

export async function searchCities(query: string, limit = 6): Promise<City[]> {
  if (!query.trim()) {
    return [];
  }

  const params = new URLSearchParams({
    q: query.trim(),
    limit: String(limit),
  });
  const response = await fetchJson<{ items: City[] }>(`/v1/cities/search?${params.toString()}`, {
    headers: {
      Accept: "application/json",
    },
  });
  return response.items;
}

export function getPanchang(cityId: string, language: LanguageCode, date?: string): Promise<PanchangResponse> {
  const params = new URLSearchParams({
    city_id: cityId,
    lang: language,
  });

  if (date) {
    params.set("date", date);
  }

  return fetchJson<PanchangResponse>(`/v1/panchang/today?${params.toString()}`, {
    headers: {
      Accept: "application/json",
    },
  });
}

export function askGuru(input: GuruAnswerInput): Promise<GuruAnswerResponse> {
  return fetchJson<GuruAnswerResponse>("/v1/web/guru/answer", {
    method: "POST",
    body: JSON.stringify({
      query: input.query,
      language: input.language,
      channel_type: "web",
      user_id: input.userId,
      channel_address: input.channelAddress,
      session_id: input.sessionId,
    }),
  });
}

export async function getProfile(userId: string): Promise<Profile | null> {
  try {
    const response = await fetchJson<{ profile: Profile }>(`/v1/profile/${userId}`, {
      headers: {
        Accept: "application/json",
      },
    });
    return response.profile;
  } catch {
    return null;
  }
}

export function upsertProfile(input: ProfileUpsertInput): Promise<Profile> {
  return fetchJson<{ profile: Profile }>("/v1/profile/upsert", {
    method: "POST",
    body: JSON.stringify({
      user_id: input.userId,
      channel_type: "web",
      channel_address: input.channelAddress,
      display_name: input.displayName ?? null,
      preferred_language: input.preferredLanguage,
      city_id: input.cityId ?? null,
      reminder_opt_in: false,
    }),
  }).then((response) => response.profile);
}

export async function getReminderSubscription(userId: string): Promise<ReminderSubscription | null> {
  try {
    const response = await fetchJson<{ subscription: ReminderSubscription }>(
      `/v1/web/reminders/${userId}?channel_type=whatsapp`,
      {
        headers: {
          Accept: "application/json",
        },
      },
    );
    return response.subscription;
  } catch {
    return null;
  }
}

export function subscribeReminder(input: ReminderSubscribeInput): Promise<ReminderSubscription> {
  return fetchJson<{ subscription: ReminderSubscription }>("/v1/web/reminders/subscribe", {
    method: "POST",
    body: JSON.stringify({
      user_id: input.userId,
      channel_type: "whatsapp",
      channel_address: input.phoneNumber,
      local_send_time: input.localSendTime,
      language: input.language,
      city_id: input.cityId,
      timezone: input.timezone ?? "Asia/Kolkata",
    }),
  }).then((response) => response.subscription);
}

export function unsubscribeReminder(userId: string): Promise<ReminderSubscription> {
  return fetchJson<{ subscription: ReminderSubscription }>("/v1/web/reminders/unsubscribe", {
    method: "POST",
    body: JSON.stringify({
      user_id: userId,
      channel_type: "whatsapp",
    }),
  }).then((response) => response.subscription);
}
