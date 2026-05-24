"""
examples/basic_usage.py — SkyLight Tracker usage demonstrations
Run with: python examples/basic_usage.py
"""

import sys
import os

# Allow running from the project root
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from skylight_tracker import SkyLightTracker


def demo_quick_check():
    print("\n" + "=" * 55)
    print("  DEMO 1: Quick Sky Quality Check")
    print("=" * 55)
    tracker = SkyLightTracker()

    for level in [1, 4, 7, 10]:
        qa = tracker.assess_sky_quality(level)
        print(
            f"  Level {level:>2}/10  →  {qa.quality_label:<12}  "
            f"~{qa.naked_eye_stars:>4,} stars  "
            f"Lim mag {qa.limiting_magnitude}"
        )


def demo_full_report():
    print("\n" + "=" * 55)
    print("  DEMO 2: Full Stargazing Report")
    print("=" * 55)
    tracker = SkyLightTracker(seed=7)
    report = tracker.generate_report(
        light_pollution_level=3,
        location_name="Yorkshire Dales, UK",
    )
    print(report.summary())
    print("\n  Top naked-eye objects tonight:")
    for obj in report.visible_objects[:8]:
        print(f"    • {obj['name']:<32} {obj['visibility']}")
    print("\n  Tips for tonight:")
    for tip in report.suggestions:
        print(f"    {tip}")


def demo_comparison():
    print("\n" + "=" * 55)
    print("  DEMO 3: City vs Country Comparison")
    print("=" * 55)
    tracker = SkyLightTracker()
    result = tracker.compare_levels(2, 8)
    print(f"\n  {result['summary']}")
    print(f"  Sky quality score difference: {result['score_difference']:.0f} points")
    print(f"  Limiting magnitude difference: {result['magnitude_difference']} mag")


def demo_observation_session():
    print("\n" + "=" * 55)
    print("  DEMO 4: Multi-location Observation Session")
    print("=" * 55)
    tracker = SkyLightTracker(seed=12)
    session = tracker.create_session("summer_tour_2024")

    sites = [
        (3, "Dark Sky Park"),
        (6, "Village edge"),
        (9, "City centre"),
    ]
    for level, name in sites:
        report = tracker.generate_report(level, location_name=name)
        session.add_report(report)
        print(f"  Added: {name} (Level {level}) — {report.sky_quality.quality_label}")

    best = session.best_conditions()
    avg = session.average_pollution()
    print(f"\n  Average pollution across sites : {avg:.1f}/10")
    print(f"  Best site                      : {best.location_name} (Level {best.light_pollution_level})")
    print(f"  Best sky quality               : {best.sky_quality.quality_label}")


def demo_light_pollution_facts():
    print("\n" + "=" * 55)
    print("  DEMO 5: Light Pollution Education")
    print("=" * 55)
    tracker = SkyLightTracker(seed=99)
    facts = tracker.get_pollution_facts(5)
    print("\n  Did you know?")
    for fact in facts:
        print(f"  {fact}")


if __name__ == "__main__":
    print("\n★" * 28)
    print("  ✦  S K Y L I G H T   T R A C K E R  ✦")
    print("  Example Usage Demonstrations")
    print("★" * 28)

    demo_quick_check()
    demo_full_report()
    demo_comparison()
    demo_observation_session()
    demo_light_pollution_facts()

    print("\n" + "★" * 56)
    print("  Run `python -m skylight_tracker report 3 --location 'My Garden'`")
    print("  for a full interactive CLI report.")
    print("★" * 56 + "\n")
