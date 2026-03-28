"use client";

import type { City, LanguageCode } from "@/lib/api";
import { CityAutocomplete } from "@/components/panchang/city-autocomplete";

export function ReminderForm({
  title,
  description,
  cityLabel,
  cityPlaceholder,
  timeLabel,
  phoneLabel,
  submitLabel,
  languageLabel,
  note,
  cityQuery,
  onCityQueryChange,
  onCitySelect,
  phoneNumber,
  onPhoneNumberChange,
  selectedTime,
  onSelectedTimeChange,
  selectedLanguage,
  onSelectedLanguageChange,
  onSubmit,
}: {
  title: string;
  description: string;
  cityLabel: string;
  cityPlaceholder: string;
  timeLabel: string;
  phoneLabel: string;
  submitLabel: string;
  languageLabel: string;
  note: string;
  cityQuery: string;
  onCityQueryChange: (value: string) => void;
  onCitySelect: (city: City) => void;
  phoneNumber: string;
  onPhoneNumberChange: (value: string) => void;
  selectedTime: string;
  onSelectedTimeChange: (value: string) => void;
  selectedLanguage: LanguageCode;
  onSelectedLanguageChange: (value: LanguageCode) => void;
  onSubmit: (event: React.FormEvent<HTMLFormElement>) => void;
}) {
  return (
    <form onSubmit={onSubmit} className="rounded-[1.75rem] border border-maroon/10 bg-white/90 p-6 shadow-sm">
      <div className="text-xs uppercase tracking-[0.24em] text-rose">{title}</div>
      <h2 className="mt-2 font-display text-3xl text-maroon">{description}</h2>
      <div className="mt-6 grid gap-5">
        <CityAutocomplete
          label={cityLabel}
          placeholder={cityPlaceholder}
          query={cityQuery}
          onQueryChange={onCityQueryChange}
          onSelect={onCitySelect}
        />
        <div>
          <label className="mb-2 block text-sm font-semibold text-maroon">{timeLabel}</label>
          <input
            type="time"
            min="05:30"
            max="08:30"
            value={selectedTime}
            onChange={(event) => onSelectedTimeChange(event.target.value)}
            className="w-full rounded-[1.25rem] border border-maroon/15 bg-white px-4 py-3 text-sm text-ink outline-none transition focus:border-maroon/35"
          />
        </div>
        <div>
          <label className="mb-2 block text-sm font-semibold text-maroon">{languageLabel}</label>
          <select
            value={selectedLanguage}
            onChange={(event) => onSelectedLanguageChange(event.target.value as LanguageCode)}
            className="w-full rounded-[1.25rem] border border-maroon/15 bg-white px-4 py-3 text-sm text-ink outline-none transition focus:border-maroon/35"
          >
            <option value="hi">Hindi</option>
            <option value="en">English</option>
            <option value="gu">Gujarati</option>
          </select>
        </div>
        <div>
          <label className="mb-2 block text-sm font-semibold text-maroon">{phoneLabel}</label>
          <input
            value={phoneNumber}
            onChange={(event) => onPhoneNumberChange(event.target.value)}
            placeholder="+91 98765 43210"
            className="w-full rounded-[1.25rem] border border-maroon/15 bg-white px-4 py-3 text-sm text-ink outline-none transition focus:border-maroon/35"
          />
        </div>
      </div>
      <p className="mt-5 text-sm leading-7 text-ink/70">{note}</p>
      <button type="submit" className="mt-6 rounded-full bg-maroon px-5 py-3 text-sm font-semibold text-white">
        {submitLabel}
      </button>
    </form>
  );
}
