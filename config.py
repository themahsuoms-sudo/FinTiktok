import os
from datetime import date

# ── Project Identity ──────────────────────────────────────────
PROJECT_NAME = "Project Name"
PROJECT_VERSION = "1.0.0"

# ── Base Paths ────────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

SOURCES_DIR = os.path.join(BASE_DIR, "Sources")
OUTPUT_DIR = os.path.join(BASE_DIR, "Output")
LOGS_DIR = os.path.join(BASE_DIR, "Logs")

SUMMARY_DIR = os.path.join(OUTPUT_DIR, "summary")
POSTINGS_DIR = os.path.join(OUTPUT_DIR, "postings")

# ── Run Date ──────────────────────────────────────────────────
RUN_DATE = date.today()

# ── Output File Naming ────────────────────────────────────────
def get_output_filename(prefix):
    return f"{prefix}_{RUN_DATE.strftime('%Y-%m-%d')}.xlsx"

# ── Logging ───────────────────────────────────────────────────
LOG_LEVEL = "INFO"
LOG_TO_FILE = True
