from alembic import op
import sqlalchemy as sa


revision = "a1b2c3d4e5f6"
down_revision = "cc987704553a"
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "utilizadores",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("nome", sa.String(length=150), nullable=False),
        sa.Column("email", sa.String(length=254), nullable=False),
        sa.Column("password_hash", sa.String(length=256), nullable=False),
        sa.Column("lingua_preferida", sa.String(length=50), nullable=True),
        sa.Column("ativo", sa.Boolean(), nullable=False),
        sa.PrimaryKeyConstraint("id"),
        sa.UniqueConstraint("email"),
    )
    op.create_index("ix_utilizadores_email", "utilizadores", ["email"], unique=False)


def downgrade():
    op.drop_index("ix_utilizadores_email", table_name="utilizadores")
    op.drop_table("utilizadores")
