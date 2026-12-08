"use client";
export default function ErrorPage({reset}: {reset: ()=>void}) {
  return <section role="alert"><h1>دریافت آگهی‌ها ممکن نشد</h1><button onClick={reset}>تلاش دوباره</button></section>;
}
