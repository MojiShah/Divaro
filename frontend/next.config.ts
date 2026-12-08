import type { NextConfig } from "next";

const config: NextConfig = {
  async rewrites() {
    const origin = new URL(process.env.API_URL || "http://127.0.0.1:8000/api").origin;
    return [{ source: "/media/:path*", destination: origin + "/media/:path*" }];
  },
};
export default config;
