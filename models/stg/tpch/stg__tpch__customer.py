from datavault4sqlmesh import stage_model

stage_model(
    name='stage.stg__tpch__customer',
    source_table='customer',
    source_schema='tpch_sf1',
    derived_columns={
        'ldts': 'sysdate()',
        'rsrc': "'TPCH.CUSTOMER'",
    },
    hashed_columns={
        'hd_CUSTOMER_N_S': {
            'is_hashdiff': True,
            'columns': ['c_nationkey', 'c_acctbal', 'c_mktsegment', 'c_comment'],
        },
        'hd_CUSTOMER_P_S': {
            'is_hashdiff': True,
            'columns': ['c_name', 'c_address', 'c_phone'],
        },
    },
)
