"""
SKSkyforge - Sovereign Alignment Calendar System

"Forge your sovereign path through the cosmos"

Copyright (C) 2025 smilinTux
SK = staycuriousANDkeepsmilin 🐧

This file is part of SKSkyforge.
Licensed under AGPL-3.0. See LICENSE for details.
"""

from importlib.metadata import PackageNotFoundError
from importlib.metadata import version as _dist_version

try:
    # One source: the installed distribution, whose version the release
    # workflow sets from the tag.
    __version__ = _dist_version("skskyforge")
except PackageNotFoundError:  # running from a bare source tree
    __version__ = "0.0.0+unknown"
__author__ = "smilinTux"
__license__ = "AGPL-3.0"

from .generators import generate_daily_entry
from .models import (
    BirthData,
    BirthTimeRange,
    CalendarRequest,
    DailyPreparation,
    Location,
    UserProfile,
)

__all__ = [
    "__version__",
    "__author__",
    "__license__",
    # Models
    "BirthData",
    "BirthTimeRange",
    "Location",
    "UserProfile",
    "CalendarRequest",
    "DailyPreparation",
    # Generators
    "generate_daily_entry",
]
