from datavault4sqlmesh import stage_model

stage_model(
    name='stage.stg__tpch__supplier',
    source_table='supplier',
    source_schema='tpch_sf1',
    derived_columns={
        'ldts': 'sysdate()',
        'rsrc': "'TPCH.SUPPLIER'",
    },
    hashed_columns={
        'HK_SUPPLIER_H': ['s_suppkey'],
        'hd_SUPPLIER_N_S': {
            'is_hashdiff': True,
            'columns': ['s_nationkey', 's_acctbal', 's_comment'],
        },
        'hd_SUPPLIER_P_S': {
            'is_hashdiff': True,
            'columns': ['s_name', 's_address', 's_phone'],
        },
    },
)
