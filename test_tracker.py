"""
Unit tests for SkyLight Tracker.
Run with: pytest tests/ -v
"""

import pytest
from datetime import datetime

from skylight_tracker.tracker import SkyLightTracker
from skylight_tracker.models import SkyQuality, StargazingReport
from skylight_tracker.constants import BORTLE_SCALE, MAX_NAKED_EYE_STARS


@pytest.fixture
def tracker():
    return SkyLightTracker(seed=42)


class TestValidation:
    def test_valid_levels(self, tracker):
        for level in range(1, 11):
            qa = tracker.assess_sky_quality(level)
            assert qa is not None

    def test_invalid_level_zero(self, tracker):
        with pytest.raises(ValueError):
            tracker.assess_sky_quality(0)

    def test_invalid_level_eleven(self, tracker):
        with pytest.raises(ValueError):
            tracker.assess_sky_quality(11)

    def test_invalid_level_negative(self, tracker):
        with pytest.raises(ValueError):
            tracker.assess_sky_quality(-1)

    def test_invalid_level_float(self, tracker):
        with pytest.raises(ValueError):
            tracker.assess_sky_quality(3.5)

    def test_invalid_level_string(self, tracker):
        with pytest.raises(ValueError):
            tracker.assess_sky_quality("5")


class TestSkyQualityAssessment:
    def test_level_1_is_excellent(self, tracker):
        qa = tracker.assess_sky_quality(1)
        assert qa.quality_label == "Excellent"
        assert qa.sky_quality_score == 100.0
        assert qa.bortle_class == 1

    def test_level_10_is_very_poor(self, tracker):
        qa = tracker.assess_sky_quality(10)
        assert qa.quality_label == "Very Poor"
        assert qa.sky_quality_score == 0.0
        assert qa.bortle_class == 9

    def test_score_decreases_with_pollution(self, tracker):
        scores = [tracker.assess_sky_quality(lvl).sky_quality_score for lvl in range(1, 11)]
        assert scores == sorted(scores, reverse=True)

    def test_star_count_decreases_with_pollution(self, tracker):
        star_counts = [tracker.assess_sky_quality(lvl).naked_eye_stars for lvl in range(1, 11)]
        assert star_counts == sorted(star_counts, reverse=True)

    def test_limiting_magnitude_decreases_with_pollution(self, tracker):
        mags = [tracker.assess_sky_quality(lvl).limiting_magnitude for lvl in range(1, 11)]
        assert mags == sorted(mags, reverse=True)

    def test_quality_label_assignment(self, tracker):
        assert tracker.assess_sky_quality(1).quality_label == "Excellent"
        assert tracker.assess_sky_quality(3).quality_label in ("Excellent", "Good")
        assert tracker.assess_sky_quality(10).quality_label == "Very Poor"

    def test_bortle_class_in_valid_range(self, tracker):
        for level in range(1, 11):
            qa = tracker.assess_sky_quality(level)
            assert 1 <= qa.bortle_class <= 9

    def test_returns_sky_quality_instance(self, tracker):
        qa = tracker.assess_sky_quality(5)
        assert isinstance(qa, SkyQuality)

    def test_location_examples_populated(self, tracker):
        qa = tracker.assess_sky_quality(1)
        assert len(qa.location_examples) > 0


class TestVisibleObjects:
    def test_more_objects_visible_in_dark_sky(self, tracker):
        qa_dark = tracker.assess_sky_quality(1)
        qa_bright = tracker.assess_sky_quality(10)
        objs_dark = tracker.predict_visible_objects(qa_dark)
        objs_bright = tracker.predict_visible_objects(qa_bright)
        assert len(objs_dark["naked_eye"]) > len(objs_bright["naked_eye"])

    def test_very_bright_objects_always_visible(self, tracker):
        """Planets like Venus should be visible even from city."""
        qa = tracker.assess_sky_quality(10)
        objs = tracker.predict_visible_objects(qa)
        names = [o["name"] for o in objs["naked_eye"]]
        assert "Venus" in names
        assert "Jupiter" in names

    def test_deep_sky_objects_only_in_dark_sky(self, tracker):
        """Ring Nebula (mag 8.8) should not be naked-eye from city."""
        qa_city = tracker.assess_sky_quality(10)
        objs = tracker.predict_visible_objects(qa_city)
        names = [o["name"] for o in objs["naked_eye"]]
        assert "Ring Nebula (M57)" not in names

    def test_sorted_by_brightness(self, tracker):
        qa = tracker.assess_sky_quality(1)
        objs = tracker.predict_visible_objects(qa)
        mags = [o["magnitude"] for o in objs["naked_eye"]]
        assert mags == sorted(mags)

    def test_telescope_objects_returned(self, tracker):
        qa = tracker.assess_sky_quality(5)
        objs = tracker.predict_visible_objects(qa)
        assert "telescope" in objs
        assert isinstance(objs["telescope"], list)


class TestSuggestions:
    def test_suggestions_returned(self, tracker):
        tips = tracker.get_suggestions(5, count=3)
        assert len(tips) == 3

    def test_suggestion_count_respected(self, tracker):
        tips = tracker.get_suggestions(1, count=2)
        assert len(tips) == 2

    def test_suggestions_are_strings(self, tracker):
        tips = tracker.get_suggestions(7, count=4)
        assert all(isinstance(t, str) for t in tips)

    def test_facts_returned(self, tracker):
        facts = tracker.get_pollution_facts(3)
        assert len(facts) == 3
        assert all(isinstance(f, str) for f in facts)


class TestComparison:
    def test_compare_returns_dict(self, tracker):
        result = tracker.compare_levels(1, 5)
        assert isinstance(result, dict)
        assert "better_level" in result
        assert "stars_difference" in result
        assert "summary" in result

    def test_darker_sky_is_better(self, tracker):
        result = tracker.compare_levels(1, 8)
        assert result["better_level"] == 1

    def test_same_level_comparison(self, tracker):
        result = tracker.compare_levels(5, 5)
        assert result["stars_difference"] == 0

    def test_invalid_compare_levels(self, tracker):
        with pytest.raises(ValueError):
            tracker.compare_levels(0, 5)
        with pytest.raises(ValueError):
            tracker.compare_levels(3, 11)


class TestReportGeneration:
    def test_report_returns_instance(self, tracker):
        report = tracker.generate_report(5)
        assert isinstance(report, StargazingReport)

    def test_report_location_name(self, tracker):
        report = tracker.generate_report(3, location_name="Brecon Beacons")
        assert report.location_name == "Brecon Beacons"

    def test_report_stars_lost_calculation(self, tracker):
        report = tracker.generate_report(1)
        assert report.stars_lost_to_pollution == 0

        report_city = tracker.generate_report(10)
        assert report_city.stars_lost_to_pollution > 0

    def test_report_percentage_sky_lost(self, tracker):
        report = tracker.generate_report(1)
        assert report.percentage_sky_lost == 0.0

        report_city = tracker.generate_report(10)
        assert report_city.percentage_sky_lost > 90

    def test_report_timestamp_defaults_to_now(self, tracker):
        before = datetime.now()
        report = tracker.generate_report(5)
        after = datetime.now()
        assert before <= report.timestamp <= after

    def test_report_custom_timestamp(self, tracker):
        ts = datetime(2024, 6, 21, 22, 0)
        report = tracker.generate_report(4, timestamp=ts)
        assert report.timestamp == ts

    def test_report_summary_is_string(self, tracker):
        report = tracker.generate_report(5)
        summary = report.summary()
        assert isinstance(summary, str)
        assert len(summary) > 0


class TestObservationSession:
    def test_create_session(self, tracker):
        session = tracker.create_session()
        assert session is not None
        assert session.session_id.startswith("session_")

    def test_session_custom_id(self, tracker):
        session = tracker.create_session("my_session")
        assert session.session_id == "my_session"

    def test_session_add_report(self, tracker):
        session = tracker.create_session()
        report = tracker.generate_report(4, location_name="Test Site")
        session.add_report(report)
        assert len(session.reports) == 1

    def test_session_average_pollution(self, tracker):
        session = tracker.create_session()
        session.add_report(tracker.generate_report(2))
        session.add_report(tracker.generate_report(4))
        session.add_report(tracker.generate_report(6))
        assert session.average_pollution() == pytest.approx(4.0)

    def test_session_best_conditions(self, tracker):
        session = tracker.create_session()
        session.add_report(tracker.generate_report(7))
        session.add_report(tracker.generate_report(2))
        session.add_report(tracker.generate_report(5))
        best = session.best_conditions()
        assert best.light_pollution_level == 2

    def test_session_empty_average(self, tracker):
        session = tracker.create_session()
        assert session.average_pollution() is None

    def test_session_notes(self, tracker):
        session = tracker.create_session()
        session.add_note("Seeing was excellent tonight.")
        assert len(session.notes) == 1
