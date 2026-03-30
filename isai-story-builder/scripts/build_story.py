#!/usr/bin/env python3
"""
ISAI Story Builder — generates a formatted story from structured input.
Usage: python3 build_story.py --input story_data.json [--output story.txt] [--email]
"""

import argparse
import json
import sys
from datetime import date


def build_story(data: dict) -> str:
    lines = []

    lines.append(f"Story Title: {data.get('title', 'Untitled')}")
    lines.append("")
    lines.append(f"Work Type: {data.get('work_type', 'Operations')}")
    lines.append("")
    lines.append("Description:")
    lines.append(data.get('description', ''))
    lines.append("")
    lines.append(f"Business Unit: {data.get('business_unit', 'ISAI')}")
    lines.append(f"Business Owner: {data.get('business_owner', '')}")
    lines.append(f"Technical Owner: {data.get('technical_owner', '')}")
    lines.append(f"Platform / App / SaaS Service Name: {data.get('platform', 'TBD')}")
    lines.append(f"Hosting Model: {data.get('hosting_model', 'Cloud')}")
    lines.append("")
    lines.append("Scope:")
    for item in data.get('scope', []):
        lines.append(f"  - {item}")
    lines.append("")
    lines.append("Out of Scope:")
    for item in data.get('out_of_scope', []):
        lines.append(f"  - {item}")
    lines.append("")
    lines.append("Assumptions:")
    for item in data.get('assumptions', []):
        lines.append(f"  - {item}")
    lines.append("")
    lines.append("Dependencies:")
    for item in data.get('dependencies', []):
        lines.append(f"  - {item}")
    lines.append("")
    lines.append(f"Data Classification Impact: {data.get('data_classification', 'Confidential')}")
    lines.append(f"AI Model Involved: {data.get('ai_model_involved', 'No')}")
    lines.append(f"Vendor Risk Reviewed: {data.get('vendor_risk_reviewed', 'No')}")
    lines.append("")
    lines.append(f"Story Points: {data.get('story_points', 'TBD')}")
    lines.append("")
    lines.append("Definition of Done:")
    for item in data.get('definition_of_done', []):
        lines.append(f"  - {item}")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Build ISAI story from JSON input")
    parser.add_argument("--input", required=True, help="Path to JSON input file")
    parser.add_argument("--output", help="Path to write story output (default: stdout)")
    args = parser.parse_args()

    with open(args.input) as f:
        data = json.load(f)

    story = build_story(data)

    if args.output:
        with open(args.output, "w") as f:
            f.write(story)
        print(f"Story written to {args.output}")
    else:
        print(story)


if __name__ == "__main__":
    main()
