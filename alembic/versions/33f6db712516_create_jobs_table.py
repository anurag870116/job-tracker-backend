"""create jobs table

Revision ID: 33f6db712516
Revises: f84a45e6f8d2
Create Date: 2026-08-10 10:49:24.757335
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql


# revision identifiers, used by Alembic.
revision: str = "33f6db712516"
down_revision: Union[str, Sequence[str], None] = "f84a45e6f8d2"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Create jobs table."""

    op.create_table(
        "jobs",
        sa.Column(
            "id",
            sa.Integer(),
            autoincrement=True,
            nullable=False,
        ),
        sa.Column(
            "title",
            sa.String(length=150),
            nullable=False,
        ),
        sa.Column(
            "location",
            sa.String(length=100),
            nullable=True,
        ),
        sa.Column(
            "job_type",
            sa.String(length=50),
            nullable=True,
        ),
        sa.Column(
            "experience",
            sa.String(length=50),
            nullable=True,
        ),
        sa.Column(
            "salary",
            sa.String(length=100),
            nullable=True,
        ),
        sa.Column(
            "status",
            sa.String(length=50),
            nullable=False,
            server_default="applied",
        ),
        sa.Column(
            "applied_date",
            sa.Date(),
            nullable=True,
        ),
        sa.Column(
            "job_url",
            sa.String(length=500),
            nullable=True,
        ),
        sa.Column(
            "description",
            sa.Text(),
            nullable=True,
        ),
        sa.Column(
            "company_id",
            sa.Integer(),
            nullable=False,
        ),
        sa.Column(
            "user_id",
            sa.Integer(),
            nullable=False,
        ),
        sa.Column(
            "created_at",
            postgresql.TIMESTAMP(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            postgresql.TIMESTAMP(timezone=True),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(
            ["company_id"],
            ["companies.id"],
            name="jobs_company_id_fkey",
        ),
        sa.ForeignKeyConstraint(
            ["user_id"],
            ["users.id"],
            name="jobs_user_id_fkey",
        ),
        sa.PrimaryKeyConstraint(
            "id",
            name="jobs_pkey",
        ),
        if_not_exists=True,
    )

    op.create_index(
        "ix_jobs_id",
        "jobs",
        ["id"],
        unique=False,
        if_not_exists=True,
    )


def downgrade() -> None:
    """Remove jobs table."""

    op.drop_index(
        "ix_jobs_id",
        table_name="jobs",
        if_exists=True,
    )

    op.drop_table(
        "jobs",
        if_exists=True,
    )