"use client";

import { useDeferredValue } from "react";
import { useQuery } from "@tanstack/react-query";

import { searchCities, type City } from "@/lib/api";

export function CityAutocomplete({
  label,
  placeholder,
  query,
  onQueryChange,
  onSelect,
}: {
  label: string;
  placeholder: string;
  query: string;
  onQueryChange: (value: string) => void;
  onSelect: (city: City) => void;
}) {
  const deferredQuery = useDeferredValue(query);
  const searchResult = useQuery({
    queryKey: ["city-search", deferredQuery],
    queryFn: () => searchCities(deferredQuery),
    enabled: deferredQuery.trim().length >= 2,
  });

  return (
    <div className="relative">
      <label className="mb-2 block text-sm font-semibold text-maroon">{label}</label>
      <input
        value={query}
        onChange={(event) => onQueryChange(event.target.value)}
        placeholder={placeholder}
        className="w-full rounded-[1.25rem] border border-maroon/15 bg-white px-4 py-3 text-sm text-ink outline-none transition focus:border-maroon/35"
      />
      {deferredQuery.trim().length >= 2 ? (
        <div className="absolute left-0 right-0 top-[calc(100%+0.5rem)] z-10 rounded-[1.5rem] border border-maroon/10 bg-white shadow-glow">
          {searchResult.isFetching ? (
            <div className="px-4 py-3 text-sm text-ink/60">Searching cities…</div>
          ) : searchResult.data?.length ? (
            <ul className="max-h-72 overflow-auto p-2">
              {searchResult.data.map((city) => (
                <li key={city.city_id}>
                  <button
                    type="button"
                    onClick={() => onSelect(city)}
                    className="flex w-full flex-col rounded-[1rem] px-3 py-3 text-left hover:bg-cream"
                  >
                    <span className="font-medium text-maroon">{city.name_local}</span>
                    <span className="text-xs uppercase tracking-[0.18em] text-rose">
                      {city.name_en} · {city.state}
                    </span>
                  </button>
                </li>
              ))}
            </ul>
          ) : (
            <div className="px-4 py-3 text-sm text-ink/60">No matching cities yet.</div>
          )}
        </div>
      ) : null}
    </div>
  );
}
