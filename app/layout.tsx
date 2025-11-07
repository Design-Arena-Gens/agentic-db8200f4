import type { Metadata } from "next";
import "./globals.css";

export const metadata: Metadata = {
  title: "InsightAgent Engine",
  description: "AI-powered marketing analysis with specialized agents",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
