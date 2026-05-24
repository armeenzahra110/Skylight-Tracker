"""
SkyLight Tracker setup configuration.
"""

from setuptools import setup, find_packages

with open("README.md", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="skylight-tracker",
    version="1.0.0",
    author="SkyLight Tracker Contributors",
    description=(
        "Estimate night sky quality based on light pollution levels — "
        "predict visible stars and generate stargazing suggestions."
    ),
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/skylight-tracker",
    packages=find_packages(exclude=["tests*", "examples*"]),
    python_requires=">=3.8",
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Scientific/Engineering :: Astronomy",
        "Intended Audience :: Science/Research",
        "Intended Audience :: Education",
    ],
    entry_points={
        "console_scripts": [
            "skylight-tracker=skylight_tracker.cli:main",
        ],
    },
    extras_require={
        "dev": [
            "pytest>=7.0",
            "pytest-cov>=4.0",
        ]
    },
    keywords=[
        "astronomy", "night sky", "light pollution", "Bortle scale",
        "stargazing", "dark sky", "telescope", "stars"
    ],
)
