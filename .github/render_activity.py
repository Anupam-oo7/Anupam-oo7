"""Render a year of daily GitHub contributions without external packages."""
import json
import math
import sys
from datetime import date

weeks = json.load(sys.stdin)["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
days = [(x, d["weekday"], d["contributionCount"], date.fromisoformat(d["date"]))
        for x, week in enumerate(weeks) for d in week["contributionDays"]]
if len(days) < 365:
    raise ValueError("Incomplete calendar")

total = sum(d[2] for d in days)
peak = max(d[2] for d in days)
palette = [
    ("#21262d", "#181d23", "#10151d"),
    ("#0e6b49", "#0a5239", "#063a2a"),
    ("#159563", "#0f754d", "#09543b"),
    ("#36c581", "#219458", "#146038"),
    ("#73eea7", "#3abd77", "#23834e"),
]
print('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 280" width="900" height="280" font-family="Arial,sans-serif">')
print(f'<title>{total:,} contributions from {days[0][3]} to {days[-1][3]}</title>')
print('<rect width="900" height="280" rx="12" fill="#0d1117"/>')
print(f'<text x="32" y="38" font-size="20" font-weight="bold" fill="#e6edf3">{total:,} contributions</text>')
print(f'<text x="865" y="38" text-anchor="end" font-size="15" fill="#a4b1c0">{days[0][3]:%d %b %Y} – {days[-1][3]:%d %b %Y}</text>')
for x, y, count, day in days:
    level = math.log1p(count) / math.log1p(max(1, peak))
    height = 3 + round(65 * level)
    top, left, right = palette[math.ceil(level * 4)]
    px = 114 + x * 14 - y * 12
    py = 131 + x * 1.45 + y * 6 - height
    print(f'<g transform="translate({px} {py:.2f})"><title>{day}: {count}</title>')
    print(f'<path fill="{left}" d="M-11 5l13 1.4v{height}l-13 -1.4Z"/>')
    print(f'<path fill="{right}" d="M2 6.4l11 -5v{height}l-11 5Z"/>')
    print(f'<path fill="{top}" d="M0 0l13 1.4 -11 5 -13 -1.4Z"/></g>')
print('<g fill="#a4b1c0" font-size="13"><text x="32" y="252">Less</text><text x="176" y="252">More</text></g>')
for i, colors in enumerate(palette):
    print(f'<rect x="{72+i*20}" y="240" width="15" height="15" rx="3" fill="{colors[0]}"/>')
print('</svg>')
