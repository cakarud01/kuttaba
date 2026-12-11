import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "Kuttaba",
  description: "Quran reading, memorization (Tahfidz), and daily Muslim worship — across web and mobile.",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="id">
      <body>{children}</body>
    </html>
  );
}
