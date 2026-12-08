import { notFound } from "next/navigation";

export type Ad = { id: number; title: string; price: number; featured_image: string; created_at: string };
export type Detail = Ad & { description: string; images: {id: number; image: string}[] };

export async function readAds<T>(path: string): Promise<T> {
  const base = (process.env.API_URL || "http://127.0.0.1:8000/api").replace(/\/+$/, "");
  const res = await fetch(base + path, { cache: "no-store" });
  if (res.status === 404) notFound();
  if (!res.ok) throw new Error("دریافت آگهی‌ها ممکن نشد.");
  return res.json();
}

export const number = new Intl.NumberFormat("fa-IR");
export const date = new Intl.DateTimeFormat("fa-IR", { dateStyle: "long", timeZone: "Asia/Tehran" });
