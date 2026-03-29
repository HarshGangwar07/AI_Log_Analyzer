import re

LOG_PATTERN = r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) (\w+) (.*)"

def parse_logs(log_lines):
    parsed = []

    for line in log_lines:
        match = re.match(LOG_PATTERN, line)

        if match:
            parsed.append({
                "timestamp": match.group(1),
                "level": match.group(2),
                "message": match.group(3)
            })
        else:
            parsed.append({
                "raw": line,
                "error": "Unparsed log"
            })

    return parsed