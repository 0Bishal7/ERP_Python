"""add an India-time view for login history

Revision ID: e1f4a7b8c9d0
Revises: bf7af57a3b33
"""

from alembic import op


revision = "e1f4a7b8c9d0"
down_revision = "bf7af57a3b33"
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute(
        """
        CREATE OR REPLACE VIEW login_history_india AS
        SELECT
            id,
            user_id,
            logged_in_at AT TIME ZONE 'Asia/Kolkata' AS logged_in_at,
            ip_address,
            location,
            user_agent
        FROM login_history
        """
    )


def downgrade() -> None:
    op.execute("DROP VIEW IF EXISTS login_history_india")
