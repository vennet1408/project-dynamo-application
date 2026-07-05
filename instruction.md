# Access Log Report

An Apache-style access log is available at `/app/access.log`. Parse it and write a
small JSON summary report to `/app/report.json`.

## Output

`/app/report.json` must be a single JSON object with exactly these three keys:

- `total_requests` (integer): the number of non-blank request lines in the log.
- `unique_ips` (integer): the number of distinct client IP addresses. The client
  IP is the first whitespace-separated field of each line.
- `top_path` (string): the request path (e.g. `/index.html`) that appears most
  often across all requests. If two paths tie for the most requests, either is
  acceptable.

Blank lines must be ignored.

## Success criteria

1. `/app/report.json` exists and parses as a JSON object.
2. `total_requests` equals the number of non-blank request lines in the log.
3. `unique_ips` equals the number of distinct client IP addresses.
4. `top_path` equals the most-frequently-requested path.
