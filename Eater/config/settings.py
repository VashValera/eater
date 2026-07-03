import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

LOG_DIR = os.path.join(BASE_DIR, "logs")
DB_DIR = os.path.join(BASE_DIR, "databases")

DEBUG = True

# ===============================
# PHASE 6 — Тайминги
# ===============================

ROW_LIMIT = 100

MIN_DELAY_MINUTES = 1
MAX_DELAY_MINUTES = 4

BIG_PAUSE_MIN_ROWS = 15
BIG_PAUSE_MAX_ROWS = 20

BIG_PAUSE_MIN_MINUTES = 5
BIG_PAUSE_MAX_MINUTES = 10