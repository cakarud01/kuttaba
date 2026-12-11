const nextConfig = {
  reactStrictMode: true,
  // Standalone output is used by the Dockerfile for a slim production image.
  // Local `next dev` still works without the standalone build.
  output: "standalone",
};

export default nextConfig;
