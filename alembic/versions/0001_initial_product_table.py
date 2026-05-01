"""initial product table

Revision ID: 0001_initial_product_table
Revises: 
Create Date: 2026-05-01 00:00:00.000000

"""

from alembic import op
import sqlalchemy as sa


revision = "0001_initial_product_table"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "product",
        sa.Column("id", sa.Integer(), primary_key=True, nullable=False),
        sa.Column("title", sa.String(length=255), nullable=False),
        sa.Column("price", sa.Numeric(precision=10, scale=2), nullable=False),
        sa.Column("count", sa.Integer(), nullable=False),
    )
    op.create_index(op.f("ix_product_id"), "product", ["id"], unique=False)


def downgrade() -> None:
    op.drop_index(op.f("ix_product_id"), table_name="product")
    op.drop_table("product")