Analyze the Apache-style access log located at `/app/access.log` and save a JSON report to `/app/report.json`.

The report must be a JSON object containing exactly these fields:

1. `total_requests`: the number of non-empty access-log entries.
2. `unique_ips`: the number of distinct client IP addresses.
3. `top_path`: the requested path that appears most frequently.

The output must be valid JSON. Count requests regardless of HTTP method or response status.
