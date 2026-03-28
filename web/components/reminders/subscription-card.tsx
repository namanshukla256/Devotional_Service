import type { ReminderSubscription } from "@/lib/api";

export function SubscriptionCard({
  subscription,
  title,
  description,
  onUnsubscribe,
  unsubscribeLabel,
}: {
  subscription: ReminderSubscription;
  title: string;
  description: string;
  unsubscribeLabel: string;
  onUnsubscribe: () => void;
}) {
  return (
    <div className="rounded-[1.75rem] border border-maroon/10 bg-white/90 p-6 shadow-sm">
      <div className="text-xs uppercase tracking-[0.24em] text-rose">{title}</div>
      <h2 className="mt-2 font-display text-3xl text-maroon">{description}</h2>
      <div className="mt-5 grid gap-3 sm:grid-cols-2">
        <Detail label="Time" value={subscription.local_send_time.slice(0, 5)} />
        <Detail label="Language" value={subscription.language.toUpperCase()} />
        <Detail label="City" value={subscription.city_id} />
        <Detail label="Destination" value={subscription.channel_address} />
      </div>
      <button
        type="button"
        onClick={onUnsubscribe}
        className="mt-6 rounded-full border border-maroon/20 px-5 py-3 text-sm font-semibold text-maroon"
      >
        {unsubscribeLabel}
      </button>
    </div>
  );
}

function Detail({ label, value }: { label: string; value: string }) {
  return (
    <div className="rounded-[1.25rem] bg-cream/80 p-4">
      <div className="text-xs uppercase tracking-[0.18em] text-rose">{label}</div>
      <div className="mt-2 text-sm font-semibold text-maroon">{value}</div>
    </div>
  );
}
