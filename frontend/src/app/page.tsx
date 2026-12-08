import Link from "next/link";
import Image from "next/image";
import { readAds, number, date, type Ad } from "@/lib/ads";

export const dynamic = "force-dynamic";

export default async function Home() {
  const ads = await readAds<Ad[]>("/ads/");
  return <>
    <div className="heading"><h1>تازه‌ترین آگهی‌ها</h1><span>{number.format(ads.length)} آگهی</span></div>
    {ads.length === 0 && <p className="empty">هنوز آگهی‌ای منتشر نشده است.</p>}
    <div className="grid">{ads.map(ad =>
      <Link href={`/ads/${ad.id}`} key={ad.id} className="card">
        <div className="cover"><Image unoptimized fill sizes="(max-width: 650px) 100vw, 33vw" src={ad.featured_image} alt={ad.title}/></div>
        <div className="caption"><time dateTime={ad.created_at}>{date.format(new Date(ad.created_at))}</time>
        <h2>{ad.title}</h2><div className="price">{number.format(ad.price)} <small>تومان</small><span aria-hidden="true">↙</span></div></div>
      </Link>)}</div>
  </>;
}
