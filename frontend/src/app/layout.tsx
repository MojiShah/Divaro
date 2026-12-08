import Link from "next/link";
import "./globals.css";

export const metadata = { title: "دیوارو | بازار آگهی‌ها", description: "آگهی‌های دیوارو با عکس، قیمت و توضیحات" };

export default function RootLayout({ children }: {children: React.ReactNode}) {
  return <html lang="fa" dir="rtl"><body>
    <header><div className="bar"><Link className="brand" href="/">دیوارو<span>●</span></Link>
    <Link href="/" className="nav">بازار آگهی‌ها</Link></div></header>
    <main>{children}</main>
  </body></html>;
}
