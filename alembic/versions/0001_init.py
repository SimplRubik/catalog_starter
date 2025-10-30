from alembic import op
import sqlalchemy as sa

revision = '0001_init'
down_revision = None
branch_labels = None
depends_on = None

def upgrade():
    op.create_table(
        'buildings',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('address', sa.String(length=255), nullable=False),
        sa.Column('latitude', sa.Float(), nullable=False),
        sa.Column('longitude', sa.Float(), nullable=False),
    )
    op.create_index('ix_buildings_address', 'buildings', ['address'])
    op.create_index('ix_buildings_latitude', 'buildings', ['latitude'])
    op.create_index('ix_buildings_longitude', 'buildings', ['longitude'])

    op.create_table(
        'activities',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('name', sa.String(length=100), nullable=False),
        sa.Column('parent_id', sa.Integer(), sa.ForeignKey('activities.id', ondelete='SET NULL'), nullable=True),
    )
    op.create_unique_constraint('uq_activities_name', 'activities', ['name'])
    op.create_index('ix_activities_parent_id', 'activities', ['parent_id'])

    op.create_table(
        'organizations',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('name', sa.String(length=255), nullable=False),
        sa.Column('building_id', sa.Integer(), sa.ForeignKey('buildings.id', ondelete='RESTRICT'), nullable=False),
    )
    op.create_index('ix_organizations_name', 'organizations', ['name'])
    op.create_index('ix_organizations_building_id', 'organizations', ['building_id'])
    op.create_unique_constraint('uq_organizations_name_building', 'organizations', ['name','building_id'])

    op.create_table(
        'phones',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('number', sa.String(length=30), nullable=False),
        sa.Column('organization_id', sa.Integer(), sa.ForeignKey('organizations.id', ondelete='CASCADE'), nullable=False),
    )
    op.create_index('ix_phones_number', 'phones', ['number'])
    op.create_index('ix_phones_organization_id', 'phones', ['organization_id'])

    op.create_table(
        'organizationactivities',
        sa.Column('organization_id', sa.Integer(), sa.ForeignKey('organizations.id', ondelete='CASCADE'), primary_key=True),
        sa.Column('activity_id', sa.Integer(), sa.ForeignKey('activities.id', ondelete='CASCADE'), primary_key=True),
    )

def downgrade():
    op.drop_table('organizationactivities')
    op.drop_index('ix_phones_organization_id', table_name='phones')
    op.drop_index('ix_phones_number', table_name='phones')
    op.drop_table('phones')
    op.drop_constraint('uq_organizations_name_building', 'organizations', type_='unique')
    op.drop_index('ix_organizations_building_id', table_name='organizations')
    op.drop_index('ix_organizations_name', table_name='organizations')
    op.drop_table('organizations')
    op.drop_index('ix_activities_parent_id', table_name='activities')
    op.drop_constraint('uq_activities_name', 'activities', type_='unique')
    op.drop_table('activities')
    op.drop_index('ix_buildings_longitude', table_name='buildings')
    op.drop_index('ix_buildings_latitude', table_name='buildings')
    op.drop_index('ix_buildings_address', table_name='buildings')
    op.drop_table('buildings')
