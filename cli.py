"""
SkyLight Tracker — Command Line Interface
Usage: python -m skylight_tracker.cli [OPTIONS]
"""

import argparse
import sys
from datetime import datetime

from .tracker import SkyLightTracker


def print_header():
    print("\n" + "★" * 60)
    print("   ✦  S K Y L I G H T   T R A C K E R  ✦")
    print("   Night Sky Quality Estimator")
    print("★" * 60)


def print_section(title: str):
    print(f"\n{'─'*50}")
    print(f"  {title}")
    print(f"{'─'*50}")


def run_full_report(args, tracker: SkyLightTracker):
    """Generate and display a full stargazing report."""
    report = tracker.generate_report(
        light_pollution_level=args.level,
        location_name=args.location,
    )

    print(report.summary())

    print_section("🌌 MILKY WAY & SKY BACKGROUND")
    print(f"  Milky Way : {report.sky_quality.milky_way_visibility}")
    print(f"  Sky Color : {report.sky_quality.background_sky_color}")
    print(f"  Bortle    : {report.sky_quality.bortle_class} — {report.sky_quality.bortle_name}")
    print(f"\n  {report.sky_quality.bortle_description}")

    print_section("👁️  NAKED-EYE OBJECTS TONIGHT")
    if report.visible_objects:
        for obj in report.visible_objects[:15]:  # Top 15
            print(
                f"  {obj['name']:<35} "
                f"mag {obj['magnitude']:>+.1f}  "
                f"({obj['type']})  —  {obj['visibility']}"
            )
        if len(report.visible_objects) > 15:
            print(f"  ... and {len(report.visible_objects) - 15} more objects")
    else:
        print("  No naked-eye deep-sky objects visible at this pollution level.")

    print_section("🔭 TELESCOPE TARGETS")
    if report.telescope_objects:
        for obj in report.telescope_objects[:10]:
            print(
                f"  {obj['name']:<35} "
                f"mag {obj['magnitude']:>+.1f}  "
                f"({obj['type']})"
            )
    else:
        print("  No additional telescope targets identified.")

    print_section("💡 STARGAZING SUGGESTIONS")
    for tip in report.suggestions:
        print(f"  {tip}")

    print_section("🌍 LIGHT POLLUTION IMPACT")
    print(f"  Stars hidden by light pollution : ~{report.stars_lost_to_pollution:,}")
    print(f"  Sky quality lost                : {report.percentage_sky_lost:.0f}%")
    print(f"  (Under pristine skies you could see ~{4548:,} stars)")
    print()
    for fact in report.light_pollution_facts:
        print(f"  {fact}")

    if args.location_examples:
        print_section("📍 SIMILAR LOCATIONS")
        for loc in report.sky_quality.location_examples:
            print(f"  • {loc}")

    print("\n" + "★" * 60 + "\n")


def run_compare(args, tracker: SkyLightTracker):
    """Compare two pollution levels."""
    comparison = tracker.compare_levels(args.level_a, args.level_b)
    qa = comparison["level_a"]["quality"]
    qb = comparison["level_b"]["quality"]

    print_section(f"📊 COMPARISON: Level {args.level_a} vs Level {args.level_b}")
    rows = [
        ("Bortle Class", qa.bortle_class, qb.bortle_class),
        ("Quality Label", qa.quality_label, qb.quality_label),
        ("Quality Score", f"{qa.sky_quality_score:.0f}/100", f"{qb.sky_quality_score:.0f}/100"),
        ("Naked-Eye Stars", f"~{qa.naked_eye_stars:,}", f"~{qb.naked_eye_stars:,}"),
        ("Limiting Magnitude", qa.limiting_magnitude, qb.limiting_magnitude),
        ("Milky Way", qa.milky_way_visibility, qb.milky_way_visibility),
        ("Sky Background", qa.background_sky_color, qb.background_sky_color),
    ]
    print(f"\n  {'Metric':<25} {'Level ' + str(args.level_a):<25} {'Level ' + str(args.level_b)}")
    print(f"  {'─'*70}")
    for metric, val_a, val_b in rows:
        print(f"  {metric:<25} {str(val_a):<25} {val_b}")

    print(f"\n  ✨ {comparison['summary']}")
    print()


def run_quick(args, tracker: SkyLightTracker):
    """Quick single-line quality check."""
    qa = tracker.assess_sky_quality(args.level)
    print(
        f"\n  Level {args.level}/10 → {qa.quality_label} sky "
        f"({qa.bortle_class}, score {qa.sky_quality_score:.0f}/100) | "
        f"~{qa.naked_eye_stars:,} stars | "
        f"Limiting mag {qa.limiting_magnitude} | "
        f"Milky Way: {qa.milky_way_visibility}\n"
    )


def main():
    parser = argparse.ArgumentParser(
        prog="skylight-tracker",
        description="SkyLight Tracker — Night sky quality estimator based on light pollution.",
    )
    subparsers = parser.add_subparsers(dest="command", help="Command to run")

    # --- report command ---
    report_parser = subparsers.add_parser("report", help="Generate a full stargazing report")
    report_parser.add_argument(
        "level",
        type=int,
        metavar="LEVEL",
        help="Light pollution level 1 (dark) to 10 (city centre)",
    )
    report_parser.add_argument(
        "--location", "-l",
        default="Unknown Location",
        help="Name of your observing site",
    )
    report_parser.add_argument(
        "--location-examples",
        action="store_true",
        help="Show example locations with similar sky conditions",
    )

    # --- compare command ---
    compare_parser = subparsers.add_parser("compare", help="Compare two pollution levels")
    compare_parser.add_argument("level_a", type=int, metavar="LEVEL_A", help="First level (1-10)")
    compare_parser.add_argument("level_b", type=int, metavar="LEVEL_B", help="Second level (1-10)")

    # --- quick command ---
    quick_parser = subparsers.add_parser("quick", help="Quick quality check for a level")
    quick_parser.add_argument("level", type=int, metavar="LEVEL", help="Pollution level (1-10)")

    # --- all-levels command ---
    subparsers.add_parser("all-levels", help="Show quality summary for all 10 pollution levels")

    args = parser.parse_args()

    print_header()
    tracker = SkyLightTracker()

    if args.command == "report":
        run_full_report(args, tracker)
    elif args.command == "compare":
        run_compare(args, tracker)
    elif args.command == "quick":
        run_quick(args, tracker)
    elif args.command == "all-levels":
        print_section("📊 ALL POLLUTION LEVELS — SUMMARY")
        print(f"\n  {'Level':<8} {'Quality':<12} {'Score':<8} {'Stars':<8} {'Lim Mag':<10} {'Bortle'}")
        print(f"  {'─'*60}")
        for lvl in range(1, 11):
            q = tracker.assess_sky_quality(lvl)
            print(
                f"  {lvl:<8} {q.quality_label:<12} "
                f"{q.sky_quality_score:<8.0f} "
                f"{q.naked_eye_stars:<8,} "
                f"{q.limiting_magnitude:<10} "
                f"{q.bortle_class} — {q.bortle_name}"
            )
        print()
    else:
        parser.print_help()
        sys.exit(0)


if __name__ == "__main__":
    main()
