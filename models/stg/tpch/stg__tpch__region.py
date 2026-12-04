from datavault4sqlmesh import stage_model

stage_model(
    name='stage.stg__tpch__region',
    source_table='region',
    source_schema='tpch_sf1',
    derived_columns={
        'ldts': 'sysdate()',
        'rsrc': "'TPCH.REGION'",
    },
)
