"""
Constants for SkyLight Tracker.
Based on the Bortle Dark-Sky Scale and astronomical data.
"""

# Maximum naked-eye stars under perfect dark skies (Bortle 1)
MAX_NAKED_EYE_STARS = 4548

# Bortle Scale: 1 (darkest) to 9 (brightest/most polluted)
# We map light pollution (1-10) to Bortle classes
BORTLE_SCALE = {
    1: {
        "class": "Class 1",
        "name": "Excellent dark-sky site",
        "description": (
            "Truly pristine sky. The zodiacal light is visible in all its glory. "
            "M33 (Triangulum Galaxy) is directly visible. The Milky Way causes "
            "noticeable shadows. Airglow is visible on the horizon."
        ),
        "limiting_magnitude": 7.6,
        "milky_way": "Spectacular — causes visible shadows",
        "naked_eye_stars": 4548,
        "background_sky": "Black",
        "examples": ["Remote desert", "High mountain peaks", "Antarctic wilderness"],
    },
    2: {
        "class": "Class 2",
        "name": "Truly dark site",
        "description": (
            "Airglow is weakly visible near the horizon. M33 is easily seen. "
            "The Milky Way shows extraordinary detail with complex cloud structures."
        ),
        "limiting_magnitude": 7.1,
        "milky_way": "Brilliant with intricate detail",
        "naked_eye_stars": 3600,
        "background_sky": "Black to gray",
        "examples": ["Remote national parks", "Rural mountains"],
    },
    3: {
        "class": "Class 3",
        "name": "Rural sky",
        "description": (
            "Some light pollution evident on the horizon. The Milky Way still "
            "looks impressive. M15, M4, M5, and M22 show some haze."
        ),
        "limiting_magnitude": 6.6,
        "milky_way": "Impressive with good structure",
        "naked_eye_stars": 2600,
        "background_sky": "Slightly gray",
        "examples": ["Rural farmland", "Remote countryside"],
    },
    4: {
        "class": "Class 4",
        "name": "Rural/suburban transition",
        "description": (
            "Light pollution domes are visible in multiple directions. The Milky Way "
            "is still impressive but lacks fine detail near the horizon."
        ),
        "limiting_magnitude": 6.1,
        "milky_way": "Still visible with good detail",
        "naked_eye_stars": 1900,
        "background_sky": "Dark gray",
        "examples": ["Small towns outskirts", "Rural transition zones"],
    },
    5: {
        "class": "Class 5",
        "name": "Suburban sky",
        "description": (
            "The Milky Way is washed out near the horizon and appears pale overhead. "
            "Light pollution domes visible over most urban centers."
        ),
        "limiting_magnitude": 5.6,
        "milky_way": "Washed out, pale overhead",
        "naked_eye_stars": 1200,
        "background_sky": "Gray to white",
        "examples": ["Suburban neighborhoods", "Town outskirts"],
    },
    6: {
        "class": "Class 6",
        "name": "Bright suburban sky",
        "description": (
            "The Milky Way is only visible near the zenith. M33 is not visible. "
            "The sky within 35° of the horizon glows grayish-white."
        ),
        "limiting_magnitude": 5.1,
        "milky_way": "Only visible near zenith",
        "naked_eye_stars": 800,
        "background_sky": "White-gray",
        "examples": ["Bright suburbs", "Small city edges"],
    },
    7: {
        "class": "Class 7",
        "name": "Suburban/urban transition",
        "description": (
            "The Milky Way is invisible or barely visible. M31 is seen with "
            "difficulty. The entire sky background is grayish-white or white."
        ),
        "limiting_magnitude": 4.6,
        "milky_way": "Invisible or barely visible",
        "naked_eye_stars": 500,
        "background_sky": "White",
        "examples": ["City outskirts", "Dense suburban areas"],
    },
    8: {
        "class": "Class 8",
        "name": "City sky",
        "description": (
            "The sky is light gray or orange. You can barely make out the Pleiades. "
            "Only the brightest Messier objects can be seen."
        ),
        "limiting_magnitude": 4.0,
        "milky_way": "Not visible",
        "naked_eye_stars": 300,
        "background_sky": "Light gray / orange",
        "examples": ["City neighborhoods", "Urban residential areas"],
    },
    9: {
        "class": "Class 9",
        "name": "Inner-city sky",
        "description": (
            "The entire sky is brightly lit, even overhead. Many people have never "
            "seen a dark sky. Only the Moon, planets, and brightest stars are visible."
        ),
        "limiting_magnitude": 3.0,
        "milky_way": "Not visible",
        "naked_eye_stars": 100,
        "background_sky": "Bright orange / white",
        "examples": ["City center", "Dense urban core", "Industrial zones"],
    },
}

# Notable celestial objects and their required limiting magnitude to observe
CELESTIAL_OBJECTS = {
    "Moon": {"magnitude": -12.7, "type": "Solar System", "always_visible": True},
    "Venus": {"magnitude": -4.9, "type": "Planet"},
    "Jupiter": {"magnitude": -2.9, "type": "Planet"},
    "Mars": {"magnitude": -2.9, "type": "Planet"},
    "Mercury": {"magnitude": -1.9, "type": "Planet"},
    "Saturn": {"magnitude": 0.7, "type": "Planet"},
    "Sirius": {"magnitude": -1.5, "type": "Star"},
    "Canopus": {"magnitude": -0.7, "type": "Star"},
    "Arcturus": {"magnitude": -0.1, "type": "Star"},
    "Vega": {"magnitude": 0.0, "type": "Star"},
    "Capella": {"magnitude": 0.1, "type": "Star"},
    "Rigel": {"magnitude": 0.1, "type": "Star"},
    "Procyon": {"magnitude": 0.4, "type": "Star"},
    "Betelgeuse": {"magnitude": 0.5, "type": "Star"},
    "Aldebaran": {"magnitude": 0.9, "type": "Star"},
    "Spica": {"magnitude": 1.0, "type": "Star"},
    "Antares": {"magnitude": 1.1, "type": "Star"},
    "Pollux": {"magnitude": 1.2, "type": "Star"},
    "Fomalhaut": {"magnitude": 1.2, "type": "Star"},
    "Deneb": {"magnitude": 1.3, "type": "Star"},
    "Mimosa": {"magnitude": 1.3, "type": "Star"},
    "Regulus": {"magnitude": 1.4, "type": "Star"},
    "Pleiades (M45)": {"magnitude": 1.6, "type": "Cluster"},
    "Castor": {"magnitude": 1.6, "type": "Star"},
    "Shaula": {"magnitude": 1.6, "type": "Star"},
    "Ursa Minor (North Star)": {"magnitude": 2.0, "type": "Star"},
    "Orion Nebula (M42)": {"magnitude": 4.0, "type": "Nebula"},
    "Andromeda Galaxy (M31)": {"magnitude": 3.4, "type": "Galaxy"},
    "Omega Centauri (NGC 5139)": {"magnitude": 3.9, "type": "Cluster"},
    "Beehive Cluster (M44)": {"magnitude": 3.7, "type": "Cluster"},
    "Hercules Cluster (M13)": {"magnitude": 5.8, "type": "Cluster"},
    "Whirlpool Galaxy (M51)": {"magnitude": 8.4, "type": "Galaxy"},
    "Triangulum Galaxy (M33)": {"magnitude": 5.7, "type": "Galaxy"},
    "Ring Nebula (M57)": {"magnitude": 8.8, "type": "Nebula"},
    "Crab Nebula (M1)": {"magnitude": 8.4, "type": "Nebula"},
    "Sombrero Galaxy (M104)": {"magnitude": 8.0, "type": "Galaxy"},
}

# Stargazing tips per pollution level range
STARGAZING_TIPS = {
    "excellent": [
        "🌌 You have one of the rarest views on Earth — treasure this sky.",
        "📷 Long-exposure astrophotography will reveal stunning nebulae and galaxies.",
        "🔭 A small telescope will reveal thousands of deep-sky objects tonight.",
        "🌠 Watch for airglow and zodiacal light — both should be visible.",
        "📝 Keep a sky journal to document your observations.",
        "🌟 The Milky Way core may cast faint shadows — let your eyes fully dark-adapt.",
    ],
    "good": [
        "🌌 Excellent conditions — the Milky Way will be a showstopper.",
        "🔭 Perfect for wide-field deep-sky observing and astrophotography.",
        "🌠 Meteor showers will be spectacular — check for active showers.",
        "👁️ Allow 20–30 minutes for full dark adaptation for best results.",
        "🗺️ Use a red-light torch to preserve your night vision.",
    ],
    "moderate": [
        "🌌 The Milky Way is visible — head to your darkest local spot.",
        "🔭 A telescope will compensate for some light pollution.",
        "🌠 Binoculars will dramatically improve your experience.",
        "🏕️ Consider a short drive to a darker rural location.",
        "⏰ Observe after midnight when sky glow from towns fades.",
        "🌙 Avoid nights with a bright Moon to maximise star counts.",
    ],
    "poor": [
        "🔭 Use a telescope with a light-pollution filter (OIII, UHC).",
        "🌙 Focus on Moon, planets, and double stars — they shine through pollution.",
        "🚗 Drive at least 30–50 km from the city for dramatically better skies.",
        "📱 Use a dark-sky finder app (Light Pollution Map, Clear Outside) to plan.",
        "🌠 Bright star clusters and planets still make rewarding targets.",
        "🌆 Urban astronomy is still worthwhile — bright objects are accessible.",
    ],
    "very_poor": [
        "🌙 Stick to Moon and bright planet observation tonight.",
        "📱 Use this time to plan future trips to dark-sky reserves.",
        "🔭 A goto-telescope mount will help find objects you can't see by eye.",
        "🌆 Join a local astronomy club — they often arrange dark-sky trips.",
        "📚 Study constellation maps so you're ready for darker conditions.",
        "🚗 The nearest dark-sky park may be worth the journey.",
    ],
}

# Light pollution impact facts for education
LIGHT_POLLUTION_FACTS = [
    "🌍 One-third of the world's population can no longer see the Milky Way.",
    "💡 99% of Europeans and North Americans live under light-polluted skies.",
    "🐦 Light pollution disrupts bird migration, affecting hundreds of millions annually.",
    "🌱 Artificial light at night disrupts plant and insect circadian rhythms.",
    "⚡ The US wastes $3 billion per year on light sent upward into the sky.",
    "🐢 Sea turtle hatchlings are disoriented by coastal light pollution.",
    "🦎 Nocturnal animals lose critical hunting and mating hours to artificial light.",
    "🔭 The Hubble Space Telescope was partly needed because ground skies are too bright.",
    "🌃 International Dark Sky Places protect over 100,000 km² of dark night sky globally.",
    "📉 Sky brightness has increased by ~10% per year in heavily populated regions.",
    "🛰️ Satellite constellations (Starlink etc.) are adding new light pollution concerns.",
    "🌙 Even modest light shielding can cut sky glow by up to 50%.",
]
