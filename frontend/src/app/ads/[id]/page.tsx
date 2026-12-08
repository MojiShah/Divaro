import Link from "next/link";
import { notFound } from "next/navigation";
import { readAds, number, date, type Detail } from "@/lib/ads";
import Gallery from "./Gallery";

export default async function AdPage({params}: {params: Promise<{id: string}>}) {
  const {id} = await params;
  if (!/^[1-9]\d*$/.test(id)) notFound();
  const ad = await readAds<Detail>(`/ads/${id}/`);
  return <><Link className="back" href="/">→ همهٔ آگهی‌ها</Link>
    <article className="detail"><Gallery title={ad.title} photos={[ad.featured_image, ...ad.images.map(i => i.image)]}/>
    <div className="info"><time>{date.format(new Date(ad.created_at))}</time><h1>{ad.title}</h1>
    <p className="amount">{number.format(ad.price)} <small>تومان</small></p>
    <h2>توضیحات آگهی</h2><p className="description">{ad.description}</p></div></article></>;
}
