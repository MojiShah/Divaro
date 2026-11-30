import type { Metadata } from "next";
import "./globals.css";


export const metadata: Metadata = {
  title: "دیوارو | سامانه آگهی آنلاین",
  description: "مشاهده جدیدترین آگهی‌ها در دیوارو",
};

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html lang="fa" dir="rtl">
      <body>{children}</body>
    </html>
  );
}
