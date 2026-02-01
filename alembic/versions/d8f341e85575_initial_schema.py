"""initial schema

Revision ID: d8f341e85575
Revises: 111e9f3c230a
Create Date: 2026-02-01 21:58:11.786913
"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "d8f341e85575"
down_revision: Union[str, Sequence[str], None] = "111e9f3c230a"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # SAFE FOR MYSQL (no FK-backed index drop)

    op.drop_index(
        op.f("ix__althamash_appointments_start_time"),
        table_name="_althamash_appointments",
    )

    op.create_index(
        "idx_doctor_start_time",
        "_althamash_appointments",
        ["doctor_id", "start_time"],
        unique=False,
    )

    op.drop_index(
        op.f("uq__althamash_patients_email"),
        table_name="_althamash_patients",
    )


def downgrade() -> None:
    op.create_index(
        op.f("uq__althamash_patients_email"),
        "_althamash_patients",
        ["email"],
        unique=True,
    )

    op.drop_index(
        "idx_doctor_start_time",
        table_name="_althamash_appointments",
    )

    op.create_index(
        op.f("ix__althamash_appointments_start_time"),
        "_althamash_appointments",
        ["start_time"],
        unique=False,
    )
