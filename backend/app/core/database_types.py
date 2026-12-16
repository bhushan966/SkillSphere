"""
Reusable SQLAlchemy database column types.

Centralize commonly used database types to ensure consistency
across all models.
"""

from sqlalchemy import DateTime
from sqlalchemy import String
from sqlalchemy.dialects.postgresql import UUID


# PostgreSQL UUID type
UUID_TYPE = UUID(as_uuid=True)

# Timestamp with timezone
TIMESTAMP_TZ = DateTime(timezone=True)

# Common string lengths
EMAIL_TYPE = String(320)
PASSWORD_HASH_TYPE = String(255)
URL_TYPE = String(500)
SLUG_TYPE = String(100)
NAME_TYPE = String(255)
DESCRIPTION_TYPE = String(1000)