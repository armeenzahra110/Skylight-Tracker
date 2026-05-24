"""
Core SkyLight Tracker logic.
Maps light pollution levels to sky quality and generates stargazing reports.
"""

import random
from datetime import datetime
from typing import List, Dict, Optional

from .constants import BORTLE_SCALE, CELESTIAL_OBJECTS, STARGAZING_TIPS, LIGHT_POLLUTION_FACTS
from .models import SkyQuality, StargazingReport, ObservationSession


# Maximum stars visible under perfect dark skies (Bortle 1)
MAX_NAKED_EYE_STARS = 4548

# Map pollution level (1-10) to Bortle class (1-9)
def _pollution_to_bortle(level: int) -> int:
    """
    Convert a 1–10 light pollution scale to a 1–9 Bortle class.

    Light pollution scale:
      1-2  → very dark rural (Bortle 1-2)
      3-4  → rural/semi-rural (Bortle 3-4)
      5-6  → suburban (Bortle 5-6)
      7-8  → urban (Bortle 7-8)
      9-10 → city centre (Bortle 9)
    """
    mapping = {1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 6, 7: 7, 8: 8, 9: 9, 10: 9}
    return mapping.get(level, 5)


def _quality_label(score: float) -> str:
    if score >= 80:
        return "Excellent"
    elif score >= 60:
        return "Good"
    elif score >= 40:
        return "Moderate"
    elif score >= 20:
        return "Poor"
    return "Very Poor"


def _quality_category(level: int) -> str:
    if level <= 2:
        return "excellent"
    elif level <= 4:
        return "good"
    elif level <= 6:
        return "moderate"
    elif level <= 8:
        return "poor"
    return "very_poor"


class SkyLightTracker:
    """
    Main class for estimating night sky quality based on light pollution levels.

    Usage:
        tracker = SkyLightTracker()
        report = tracker.generate_report(pollution_level=3, location_name="Peak District")
        print(report.summary())
    """

    def __init__(self, seed: Optional[int] = None):
        """
        Initialise the tracker.

        Args:
            seed: Optional random seed for reproducible tip/fact selection.
        """
        self._rng = random.Random(seed)

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    def assess_sky_quality(self, light_pollution_level: int) -> SkyQuality:
        """
        Assess night sky quality for a given light pollution level.

        Args:
            light_pollution_level: Integer from 1 (pristine) to 10 (city centre).

        Returns:
            SkyQuality object with all quality metrics.

        Raises:
            ValueError: If level is outside the 1-10 range.
        """
        self._validate_level(light_pollution_level)

        bortle_class = _pollution_to_bortle(light_pollution_level)
        bortle_data = BORTLE_SCALE[bortle_class]

        # Sky quality score: higher pollution → lower score
        # Score = 100 × (1 - (level-1)/9)
        sky_quality_score = 100 * (1 - (light_pollution_level - 1) / 9)

        return SkyQuality(
            light_pollution_level=light_pollution_level,
            bortle_class=bortle_class,
            bortle_name=bortle_data["name"],
            bortle_description=bortle_data["description"],
            limiting_magnitude=bortle_data["limiting_magnitude"],
            milky_way_visibility=bortle_data["milky_way"],
            naked_eye_stars=bortle_data["naked_eye_stars"],
            background_sky_color=bortle_data["background_sky"],
            sky_quality_score=round(sky_quality_score, 1),
            quality_label=_quality_label(sky_quality_score),
            location_examples=bortle_data["examples"],
        )

    def predict_visible_objects(
        self, sky_quality: SkyQuality
    ) -> Dict[str, List[Dict]]:
        """
        Predict which celestial objects are visible given sky quality.

        Returns:
            Dictionary with 'naked_eye' and 'telescope' lists.
        """
        lim_mag = sky_quality.limiting_magnitude
        naked_eye: List[Dict] = []
        telescope_bonus: List[Dict] = []

        for name, data in CELESTIAL_OBJECTS.items():
            mag = data["magnitude"]
            obj_type = data["type"]

            if mag <= lim_mag:
                visibility = self._visibility_description(mag, lim_mag)
                naked_eye.append({
                    "name": name,
                    "magnitude": mag,
                    "type": obj_type,
                    "visibility": visibility,
                })
            elif mag <= lim_mag + 3.5:
                # Accessible with a small telescope (3.5 mag gain)
                telescope_bonus.append({
                    "name": name,
                    "magnitude": mag,
                    "type": obj_type,
                    "visibility": "Requires telescope",
                })

        # Sort by brightness (lowest magnitude = brightest)
        naked_eye.sort(key=lambda x: x["magnitude"])
        telescope_bonus.sort(key=lambda x: x["magnitude"])

        return {"naked_eye": naked_eye, "telescope": telescope_bonus}

    def get_suggestions(self, light_pollution_level: int, count: int = 4) -> List[str]:
        """
        Return actionable stargazing suggestions for a given pollution level.

        Args:
            light_pollution_level: 1-10 pollution level.
            count: Number of suggestions to return.

        Returns:
            List of suggestion strings.
        """
        self._validate_level(light_pollution_level)
        category = _quality_category(light_pollution_level)
        tips = STARGAZING_TIPS[category]
        return self._rng.sample(tips, min(count, len(tips)))

    def get_pollution_facts(self, count: int = 3) -> List[str]:
        """Return a selection of light pollution education facts."""
        return self._rng.sample(LIGHT_POLLUTION_FACTS, min(count, len(LIGHT_POLLUTION_FACTS)))

    def compare_levels(
        self, level_a: int, level_b: int
    ) -> Dict:
        """
        Compare two pollution levels and quantify the difference.

        Args:
            level_a: First pollution level (1-10).
            level_b: Second pollution level (1-10).

        Returns:
            Dict with comparison metrics.
        """
        self._validate_level(level_a)
        self._validate_level(level_b)

        qa = self.assess_sky_quality(level_a)
        qb = self.assess_sky_quality(level_b)

        stars_difference = abs(qa.naked_eye_stars - qb.naked_eye_stars)
        mag_difference = abs(qa.limiting_magnitude - qb.limiting_magnitude)
        score_difference = abs(qa.sky_quality_score - qb.sky_quality_score)

        better = qa if qa.sky_quality_score >= qb.sky_quality_score else qb
        worse = qb if better is qa else qa

        return {
            "level_a": {"level": level_a, "quality": qa},
            "level_b": {"level": level_b, "quality": qb},
            "better_level": better.light_pollution_level,
            "stars_difference": stars_difference,
            "magnitude_difference": round(mag_difference, 1),
            "score_difference": round(score_difference, 1),
            "summary": (
                f"Level {better.light_pollution_level} offers {stars_difference:,} more "
                f"naked-eye stars and {mag_difference:.1f} magnitudes deeper sky "
                f"than level {worse.light_pollution_level}."
            ),
        }

    def generate_report(
        self,
        light_pollution_level: int,
        location_name: str = "Unknown Location",
        timestamp: Optional[datetime] = None,
        suggestion_count: int = 4,
        fact_count: int = 3,
    ) -> StargazingReport:
        """
        Generate a full stargazing report for a location.

        Args:
            light_pollution_level: 1-10 scale (1 = pristine, 10 = city centre).
            location_name: Name of the observation site.
            timestamp: Observation time (defaults to now).
            suggestion_count: Number of tips to include.
            fact_count: Number of educational facts to include.

        Returns:
            StargazingReport with all metrics, objects, and suggestions.
        """
        self._validate_level(light_pollution_level)

        sky_quality = self.assess_sky_quality(light_pollution_level)
        objects = self.predict_visible_objects(sky_quality)
        suggestions = self.get_suggestions(light_pollution_level, suggestion_count)
        facts = self.get_pollution_facts(fact_count)

        stars_lost = MAX_NAKED_EYE_STARS - sky_quality.naked_eye_stars
        percentage_lost = (stars_lost / MAX_NAKED_EYE_STARS) * 100

        return StargazingReport(
            timestamp=timestamp or datetime.now(),
            location_name=location_name,
            light_pollution_level=light_pollution_level,
            sky_quality=sky_quality,
            visible_objects=objects["naked_eye"],
            telescope_objects=objects["telescope"],
            suggestions=suggestions,
            light_pollution_facts=facts,
            stars_lost_to_pollution=stars_lost,
            percentage_sky_lost=round(percentage_lost, 1),
        )

    def create_session(self, session_id: Optional[str] = None) -> ObservationSession:
        """Create a new observation session."""
        sid = session_id or f"session_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        return ObservationSession(session_id=sid, start_time=datetime.now())

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _validate_level(level: int) -> None:
        if not isinstance(level, int) or not (1 <= level <= 10):
            raise ValueError(
                f"Light pollution level must be an integer between 1 and 10, got {level!r}"
            )

    @staticmethod
    def _visibility_description(obj_magnitude: float, limiting_magnitude: float) -> str:
        margin = limiting_magnitude - obj_magnitude
        if obj_magnitude < 0:
            return "Brilliant — impossible to miss"
        elif obj_magnitude <= 1.5:
            return "Very bright and easy"
        elif margin >= 2.0:
            return "Easy naked-eye object"
        elif margin >= 1.0:
            return "Clear naked-eye object"
        elif margin >= 0.3:
            return "Visible with dark-adapted eyes"
        else:
            return "At the limit — averted vision helps"
