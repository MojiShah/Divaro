import PageHeader from "@/components/common/PageHeader";
import useAds from "@/hooks/useAds";
import { formatPrice, getMediaUrl } from "@/lib/formatters";

export default function AdsPage() {
  const { state, refresh } = useAds();

  return (
    <section className="space-y-6">
      <PageHeader
        title="مدیریت آگهی‌ها"
        description="آگهی‌های منتشرشده در دیوارو را مشاهده کنید."
      />

      {state.status === "loading" && (
        <p role="status">در حال دریافت آگهی‌ها…</p>
      )}

      {state.status === "error" && (
        <div role="alert" className="space-y-3 rounded-xl border p-4">
          <p>{state.message}</p>
          <button
            type="button"
            onClick={refresh}
            className="rounded-lg border px-4 py-2"
          >
            تلاش دوباره
          </button>
        </div>
      )}

      {state.status === "success" && (
        state.ads.length === 0 ? (
          <p className="rounded-xl border border-dashed p-6 text-center">
            هنوز آگهی‌ای ثبت نشده است.
          </p>
        ) : (
          <ul className="grid gap-4 sm:grid-cols-2 xl:grid-cols-3">
            {state.ads.map((ad) => (
              <li
                key={ad.id}
                className="overflow-hidden rounded-2xl border bg-card"
              >
                <img
                  src={getMediaUrl(ad.featured_image)}
                  alt={ad.title}
                  loading="lazy"
                  className="aspect-4/3 w-full object-cover"
                />
                <div className="space-y-2 p-4">
                  <h2 className="font-bold">{ad.title}</h2>
                  <p className="text-sm text-muted-foreground">
                    {formatPrice(ad.price)}
                  </p>
                </div>
              </li>
            ))}
          </ul>
        )
      )}
    </section>
  );
}