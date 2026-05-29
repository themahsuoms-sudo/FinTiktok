import os
from datetime import date

# Project Identity
PROJECT_NAME = "Tiny Wallet Club"
PROJECT_VERSION = "1.0.0"
ACCOUNT_NAME = "Tiny Wallet Club"
TARGET_AUDIENCE = "teens and young adults"
ANIMATION_STYLE = "2D pastel cartoons"
GROWTH_PHASE = "growth first, monetization later"

# Base Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

SOURCES_DIR = os.path.join(BASE_DIR, "Sources")
OUTPUT_DIR = os.path.join(BASE_DIR, "Output")
LOGS_DIR = os.path.join(BASE_DIR, "Logs")

SUMMARY_DIR = os.path.join(OUTPUT_DIR, "summary")
POSTINGS_DIR = os.path.join(OUTPUT_DIR, "postings")

# Content Planning
STARTER_BATCH_SIZE = 5
DEFAULT_POSTING_CADENCE_DAYS = 1

# Run Date
RUN_DATE = date.today()


def get_output_filename(prefix):
    """Return a dated Excel filename for legacy report outputs."""
    return f"{prefix}_{RUN_DATE.strftime('%Y-%m-%d')}.xlsx"


# Logging
LOG_LEVEL = "INFO"
LOG_TO_FILE = True
