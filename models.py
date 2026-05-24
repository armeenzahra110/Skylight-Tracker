"""
Data models for SkyLight Tracker.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Optional
from datetime import datetime


@dataclass
class SkyQuality:
    """Represents the quality assessment of the night sky."""

    light_pollution_level: int  # 1-10 scale
    bortle_class: int           # 1-9 Bortle scale equivalent
    bortle_name: str
    bortle_description: str
    limiting_magnitude: float
    milky_way_visibility: str
    naked_eye_stars: int
    background_sky_color: str
    sky_quality_score: float    # 0-100 percentage score
    quality_label: str          # Excellent / Good / Moderate / Poor / Very Poor
    location_examples: List[str] = field(default_factory=list)

    def __str__(self) -> str:
        return (
            f"Sky Quality: {self.quality_label} "
            f"(Pollution Level {self.light_pollution_level}/10, "
            f"{self.bortle_class})"
        )


@dataclass
class StargazingReport:
    """Full stargazing report for a given location and conditions."""

    timestamp: datetime
    location_name: str
    light_pollution_level: int
    sky_quality: SkyQuality
    visible_objects: List[Dict]          # Objects visible with naked eye
    telescope_objects: List[Dict]        # Objects visible with telescope
    suggestions: List[str]               # Actionable tips
    light_pollution_facts: List[str]     # Educational facts
    stars_lost_to_pollution: int         # How many stars hidden by light pollution
    percentage_sky_lost: float           # % of potential sky view lost

    def summary(self) -> str:
        """Return a concise human-readable summary."""
        return (
            f"\n{'='*60}\n"
            f"  SKYLIGHT TRACKER — STARGAZING REPORT\n"
            f"{'='*60}\n"
            f"  Location   : {self.location_name}\n"
            f"  Timestamp  : {self.timestamp.strftime('%Y-%m-%d %H:%M')}\n"
            f"  Pollution  : {self.light_pollution_level}/10\n"
            f"  Bortle     : {self.sky_quality.bortle_class} — "
            f"{self.sky_quality.bortle_name}\n"
            f"  Quality    : {self.sky_quality.quality_label} "
            f"({self.sky_quality.sky_quality_score:.0f}/100)\n"
            f"  Stars Visible : ~{self.sky_quality.naked_eye_stars:,} naked eye\n"
            f"  Stars Hidden  : ~{self.stars_lost_to_pollution:,} "
            f"({self.percentage_sky_lost:.0f}% sky lost)\n"
            f"  Milky Way  : {self.sky_quality.milky_way_visibility}\n"
            f"  Limit Mag  : {self.sky_quality.limiting_magnitude}\n"
            f"{'='*60}"
        )


@dataclass
class ObservationSession:
    """Tracks a user's observation session with multiple readings."""

    session_id: str
    start_time: datetime
    reports: List[StargazingReport] = field(default_factory=list)
    notes: List[str] = field(default_factory=list)

    def add_report(self, report: StargazingReport) -> None:
        self.reports.append(report)

    def add_note(self, note: str) -> None:
        self.notes.append(note)

    def average_pollution(self) -> Optional[float]:
        if not self.reports:
            return None
        return sum(r.light_pollution_level for r in self.reports) / len(self.reports)

    def best_conditions(self) -> Optional[StargazingReport]:
        if not self.reports:
            return None
        return min(self.reports, key=lambda r: r.light_pollution_level)
