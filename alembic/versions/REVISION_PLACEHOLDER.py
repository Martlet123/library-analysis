"""
Alembic 迁移脚本模板
"""

from alembic import op
import sqlalchemy as sa
from sqlalchemy import Column, String, Integer, DateTime, Boolean, Date, Enum, Float, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

# revision identifiers, used by Alembic.
revision = 'REVISION_PLACEHOLDER'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    """升级迁移"""
    pass


def downgrade() -> None:
    """降级迁移"""
    pass
