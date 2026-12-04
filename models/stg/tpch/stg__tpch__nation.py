from datavault4sqlmesh import stage_model

stage_model(
    name='stage.stg__tpch__nation',
    source_table='nation',
    source_schema='tpch_sf1',
    derived_columns={
        'ldts': 'sysdate()',
        'rsrc': "'TPCH.NATION'",
    },
)
