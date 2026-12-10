
import json
from urllib.request import urlopen
from pathlib import Path

API_URL = "http://127.0.0.1:8000/students"

with urlopen(API_URL, timeout=15) as response:
    students = json.loads(response.read().decode())

names = [s["name"] for s in students]
scores = [s["score"] for s in students]

average = sum(scores) / len(scores)

print("Number of students:", len(students))
print(f"Class average score: {average:.2f}")

# Generate a bar chart using SVG
svg = [
    '<svg xmlns="http://www.w3.org/2000/svg" width="800" height="450">',
    '<rect width="100%" height="100%" fill="white"/>',
    '<text x="400" y="35" text-anchor="middle" font-size="22">Student Test Scores</text>'
]

for i, (name, score) in enumerate(zip(names, scores)):
    x = 100 + i * 100
    height = score * 3
    y = 370 - height

    svg.append(
        f'<rect x="{x}" y="{y}" width="50" height="{height}" fill="steelblue"/>'
    )
    svg.append(
        f'<text x="{x+25}" y="395" text-anchor="middle" font-size="12">{name}</text>'
    )
    svg.append(
        f'<text x="{x+25}" y="{y-8}" text-anchor="middle" font-size="12">{score}</text>'
    )

avg_y = 370 - average * 3
svg.append(
    f'<line x1="70" y1="{avg_y}" x2="750" y2="{avg_y}" stroke="red" stroke-dasharray="6,4"/>'
)
svg.append(
    f'<text x="750" y="{avg_y-8}" text-anchor="end" fill="red">Average: {average:.2f}</text>'
)
svg.append("</svg>")

output = Path("data/student_scores.svg")
output.parent.mkdir(exist_ok=True)
output.write_text("\n".join(svg), encoding="utf-8")

print("Bar chart saved to:", output)
