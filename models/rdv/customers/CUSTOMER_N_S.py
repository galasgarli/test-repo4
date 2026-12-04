from datavault4sqlmesh import satellite_model

satellite_model(
    name='rdv.CUSTOMER_N_S',
    parent_hash_key='hk_customer_h',
    hash_diff='hd_CUSTOMER_N_S',
    payload=['C_NATIONKEY', 'C_ACCTBAL', 'C_MKTSEGMENT', 'C_COMMENT'],
    source_schema='stage',
    source_table='stg__tpch__customer',
)
