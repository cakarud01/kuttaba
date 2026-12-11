export function apiBaseUrl(): string {
  // Browser-side default: the API host published on the host loopback is localhost:8000.
  // In Docker Compose the web container reaches the API via the service name `api`,
  // but this page runs at SSR time inside the web container, so we use the internal
  // hostname by default and allow override via NEXT_PUBLIC_API_BASE_URL / API_BASE_URL.
  return (
    process.env.API_BASE_URL ||
    process.env.NEXT_PUBLIC_API_BASE_URL ||
    "http://api:8000"
  );
}
