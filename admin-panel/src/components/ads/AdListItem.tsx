
import type { AdListItem as AdListItemData, } from "@/types/ad";
import AdThumbnail from "./AdThumbnail";
import { formatDate, formatPrice } from "@/lib/formatters";

interface IAdListItemProps {
    ad: AdListItemData;
}

export default function AdListItem({ ad }: IAdListItemProps) {
    return (
        <li className=" grid grid-cols-2 items-center gap-4 rounded-xl border bg-card p-4 
            transition-colors hover:bg-muted/30 md:grid-cols-[minmax(0,1fr)_10rem_8rem">
                
            {/* Image and title */}
            <div className="col-span-2 flex min-w-0 items-center gap-3 md:col-span-1">
                <AdThumbnail key={ad.featured_image} image={ad.featured_image} />
                <div className="min-w-0 space-y-1">
                    <h3 className="wrap-break-word text-sm font-bold leading-6">{ad.title}</h3>
                    <p className="text-xs text-muted-foreground">شناسه: {ad.id.toLocaleString("fa-IR")}</p>
                </div>
            </div>

            {/* Price */}
            <div className="min-w-0 space-y-1">
                <p className="text-xs text-muted-foreground md:hidden">قیمت</p>
                <p className="wrap-break-word text-sm font-bold tabular-nums">{formatPrice(ad.price)}</p>
            </div>

            {/* Date */}
            <div className="min-w-0 space-y-1">
                <p className="text-xs text-muted-foreground md:hidden">تاریخ ثبت</p>
                <time dateTime={formatDate(ad.created_at)} className="text-xs text-muted-foreground">
                    {formatDate(ad.created_at)}
                </time>
            </div>

        </li>
    )
}
