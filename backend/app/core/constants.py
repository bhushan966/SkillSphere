# Placeholder for shared constants.
"""
Application constants.

This module contains static values shared across the SkillSphere backend.

Do NOT store secrets, credentials, or environment-specific values here.
Those belong in config.py and should be loaded from environment variables.
"""

# ---------------------------------------------------------------------
# Application
# ---------------------------------------------------------------------

APP_NAME = "SkillSphere"
APP_DESCRIPTION = "AI-native innovation ecosystem."
API_VERSION = "v1"

# ---------------------------------------------------------------------
# API
# ---------------------------------------------------------------------

API_PREFIX = f"/api/{API_VERSION}"

# ---------------------------------------------------------------------
# Pagination
# ---------------------------------------------------------------------

DEFAULT_PAGE = 1
DEFAULT_PAGE_SIZE = 20
MAX_PAGE_SIZE = 100

# ---------------------------------------------------------------------
# Time
# ---------------------------------------------------------------------

SECONDS_PER_MINUTE = 60
MINUTES_PER_HOUR = 60
HOURS_PER_DAY = 24

# ---------------------------------------------------------------------
# Health Check
# ---------------------------------------------------------------------

HEALTH_STATUS = "healthy"

# ---------------------------------------------------------------------
# Content Types
# ---------------------------------------------------------------------

JSON_CONTENT_TYPE = "application/json"

# ---------------------------------------------------------------------
# Supported File Uploads
# ---------------------------------------------------------------------

SUPPORTED_IMAGE_EXTENSIONS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".webp",
}

SUPPORTED_DOCUMENT_EXTENSIONS = {
    ".pdf",
    ".docx",
    ".txt",
    ".md",
}

# ---------------------------------------------------------------------
# User Roles (Initial)
# ---------------------------------------------------------------------

ROLE_ADMIN = "admin"
ROLE_ENGINEER = "engineer"
ROLE_ORGANIZATION = "organization"

SYSTEM_ROLES = {
    ROLE_ADMIN,
    ROLE_ENGINEER,
    ROLE_ORGANIZATION,
}

# ---------------------------------------------------------------------
# Database Field Lengths
# ---------------------------------------------------------------------

NAME_MAX_LENGTH = 255
SLUG_MAX_LENGTH = 100
DESCRIPTION_MAX_LENGTH = 1000


# -----------------------------------------------------------------------
EMAIL_MAX_LENGTH = 320
PASSWORD_HASH_MAX_LENGTH = 255
URL_MAX_LENGTH = 500