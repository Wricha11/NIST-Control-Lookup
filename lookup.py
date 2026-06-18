"""
NIST 800-53 Rev 5 Control Lookup
A command-line tool for searching NIST SP 800-53 Revision 5 security controls
by ID, family, or keyword.

Maps to GRC workflows: SSP authoring, control assessment, POA&M drafting,
and continuous monitoring where quick control reference is needed.

Usage:
    python lookup.py AC-7
    python lookup.py --family "Access Control"
    python lookup.py --search audit
    python lookup.py --list
"""

import argparse
import json
import sys
from pathlib import Path

CONTROLS_FILE = Path(__file__).parent / "controls.json"


def load_controls():
    """Load the control catalog from disk. Returns a list of control dicts."""
    if not CONTROLS_FILE.exists():
        sys.exit(f"Error: {CONTROLS_FILE} not found.")
    with open(CONTROLS_FILE) as f:
        data = json.load(f)
    return data["controls"]


def find_by_id(controls, control_id):
    """Find a single control by exact ID match (case-insensitive)."""
    target = control_id.upper()
    for c in controls:
        if c["id"] == target:
            return c
    return None


def find_by_family(controls, family):
    """Find all controls whose family name contains the given string."""
    family_lower = family.lower()
    matches = []
    for c in controls:
        if family_lower in c["family"].lower():
            matches.append(c)
    return matches


def search_keyword(controls, keyword):
    """Find all controls whose title or description contains the keyword."""
    keyword_lower = keyword.lower()
    matches = []
    for c in controls:
        haystack = c["title"].lower() + " " + c["description"].lower()
        if keyword_lower in haystack:
            matches.append(c)
    return matches


def print_control(c):
    """Print a single control in a readable format."""
    print()
    print(f"[{c['id']}] {c['title']}")
    print(f"Family: {c['family']}")
    print(f"Baselines: {', '.join(c['baselines'])}")
    print()
    print(c["description"])
    print()
    print(f"Related controls: {', '.join(c['related'])}")
    print("-" * 70)


def list_all(controls):
    """Print a compact list of every control: ID, family, title."""
    sorted_controls = sorted(controls, key=lambda c: c["id"])
    for c in sorted_controls:
        print(f"  {c['id']:6}  {c['family']:45}  {c['title']}")
    print(f"\nTotal: {len(controls)} controls")


def main():
    parser = argparse.ArgumentParser(
        description="Look up NIST 800-53 Rev 5 security controls."
    )
    parser.add_argument("control_id", nargs="?", help="Control ID, e.g. AC-7")
    parser.add_argument("--family", "-f", help="Filter by control family (partial match)")
    parser.add_argument("--search", "-s", help="Keyword search in title and description")
    parser.add_argument("--list", "-l", action="store_true", help="List all controls")
    args = parser.parse_args()

    controls = load_controls()

    if args.list:
        list_all(controls)
        return

    if args.control_id:
        result = find_by_id(controls, args.control_id)
        if result is None:
            print(f"No control found with ID '{args.control_id}'")
            sys.exit(1)
        print_control(result)
        return

    if args.family:
        results = find_by_family(controls, args.family)
        if not results:
            print(f"No controls found in family '{args.family}'")
            sys.exit(1)
        for c in results:
            print_control(c)
        print(f"\n{len(results)} result(s).")
        return

    if args.search:
        results = search_keyword(controls, args.search)
        if not results:
            print(f"No controls match keyword '{args.search}'")
            sys.exit(1)
        for c in results:
            print_control(c)
        print(f"\n{len(results)} result(s).")
        return

    parser.print_help()


if __name__ == "__main__":
    main()
