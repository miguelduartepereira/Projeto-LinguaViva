from alembic import op
import sqlalchemy as sa


revision = "b2c3d4e5f6a7"
down_revision = "a1b2c3d4e5f6"
branch_labels = None
depends_on = None


def upgrade():
    with op.batch_alter_table("licoes") as batch_op:
        batch_op.add_column(sa.Column("utilizador_id", sa.Integer(), nullable=True))
        batch_op.create_foreign_key(
            "fk_licoes_utilizador_id", "utilizadores", ["utilizador_id"], ["id"]
        )


def downgrade():
    with op.batch_alter_table("licoes") as batch_op:
        batch_op.drop_constraint("fk_licoes_utilizador_id", type_="foreignkey")
        batch_op.drop_column("utilizador_id")
