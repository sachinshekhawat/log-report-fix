Analyze the traffic in the access log located at `/app/access.log`. Write a summary report to `/app/report.json` in JSON format.

1. The output file must be located exactly at `/app/report.json`.
2. The JSON must contain a `total_requests` key with the integer value of the total number of log requests.
3. The JSON must contain a `unique_ips` key with the integer count of unique client IP addresses.
4. The JSON must contain a `top_path` key with the string value of the most frequently requested path.
