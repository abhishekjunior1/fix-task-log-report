An Apache-style access log lives at /app/access.log. Parse it and write a JSON report to /app/report.json with these exact keys:

- "total_requests": integer count of all log lines (excluding blanks)
- "unique_ips": integer count of distinct client IP addresses
- "top_path": string, the request path with the highest count (e.g. "/index.html")

Success criteria:

1. /app/report.json exists and is valid JSON.
2. "total_requests" equals the number of non-blank lines in the log.
3. "unique_ips" equals the number of distinct source IPs in the log.
4. "top_path" is the request path that appears most frequently.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
