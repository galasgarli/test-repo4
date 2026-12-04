from datavault4sqlmesh import satellite_v1_model

satellite_v1_model(
    name='rdv.CUSTOMER_N_S_v1',
    parent_hash_key='hk_customer_h',
    hash_diff='hd_CUSTOMER_N_S',
    payload=['C_NATIONKEY', 'C_ACCTBAL', 'C_MKTSEGMENT', 'C_COMMENT'],
    sat_v0_table='customer_n_s',
    sat_v0_schema='rdv',
)
