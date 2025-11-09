"""Initial tables for AI Home Sustainability Hub

Revision ID: 20251024_initial
Revises: None
Create Date: 2025-10-24 21:00:00
"""

from alembic import op
import sqlalchemy as sa

# Revision identifiers
revision = '20251024_initial'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    """Create initial tables: energy_usage, water_usage, alerts"""
    # Energy Usage Table
    op.create_table(
        'energy_usage',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('date', sa.Date, nullable=False),
        sa.Column('temperature', sa.Float),
        sa.Column('humidity', sa.Float),
        sa.Column('usage', sa.Float, nullable=False),
        sa.Column('predicted', sa.Float)
    )

    # Water Usage Table
    op.create_table(
        'water_usage',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('date', sa.Date, nullable=False),
        sa.Column('temperature', sa.Float),
        sa.Column('usage', sa.Float, nullable=False),
        sa.Column('predicted', sa.Float)
    )

    # Alerts Table
    op.create_table(
        'alerts',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('date', sa.DateTime, nullable=False),
        sa.Column('type', sa.String(50), nullable=False),  # 'energy' or 'water'
        sa.Column('message', sa.String(255), nullable=False)
    )


def downgrade():
    """Drop all tables"""
    op.drop_table('alerts')
    op.drop_table('water_usage')
    op.drop_table('energy_usage')
