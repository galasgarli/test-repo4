from datavault4sqlmesh import stage_model

stage_model(
    name='stage.stg__tpch__partsupp',
    source_table='partsupp',
    source_schema='tpch_sf1',
    derived_columns={
        'ldts': 'sysdate()',
        'rsrc': "'TPCH.PARTSUPP'",
    },
    hashed_columns={
        'HK_PART_H': ['ps_partkey'],
        'HK_SUPPLIER_H': ['ps_suppkey'],
        'HK_PART_SUPPLIER_L': ['ps_partkey', 'ps_suppkey'],
        'hd_PART_SUPPLIER_N_S': {
            'is_hashdiff': True,
            'columns': ['ps_availqty', 'ps_supplycost', 'ps_comment'],
        },
    },
)
