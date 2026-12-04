from datavault4sqlmesh import satellite_v1_model

satellite_v1_model(
    name='rdv.CUSTOMER_P_S_v1',
    parent_hash_key='hk_customer_h',
    hash_diff='hd_CUSTOMER_P_S',
    payload=['C_NAME', 'C_ADDRESS', 'C_PHONE'],
    sat_v0_table='customer_p_s',
    sat_v0_schema='rdv',
)
