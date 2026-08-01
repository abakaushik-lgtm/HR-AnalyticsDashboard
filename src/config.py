import os

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
RAW_DATA_PATH = os.path.join(BASE_DIR, "data", "raw", "raw_hr_dataset.csv")
PROCESSED_DATA_PATH = os.path.join(BASE_DIR, "data", "processed", "cleaned_hr_dataset.csv")
DB_PATH = os.path.join(BASE_DIR, "data", "processed", "hr_analytics.db")
MODEL_DIR = os.path.join(BASE_DIR, "models")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")
DASHBOARD_IMAGES_DIR = os.path.join(BASE_DIR, "dashboard_images")

# Theme Palette (Dark Glassmorphism)
COLOR_PRIMARY = "#3B82F6"
COLOR_SUCCESS = "#10B981"
COLOR_WARNING = "#F59E0B"
COLOR_DANGER = "#EF4444"
COLOR_PURPLE = "#8B5CF6"
COLOR_CYAN = "#06B6D4"
COLOR_DARK_BG = "#0F172A"
COLOR_CARD_BG = "#1E293B"
COLOR_TEXT = "#F8FAFC"
COLOR_MUTED = "#94A3B8"

GITHUB_TOPICS = [
    "python", "sql", "power-bi", "streamlit", "plotly", "hr-analytics",
    "machine-learning", "data-analysis", "business-intelligence",
    "dashboard", "employee-analytics"
]
