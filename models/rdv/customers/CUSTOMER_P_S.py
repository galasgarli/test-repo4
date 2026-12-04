from datavault4sqlmesh import satellite_model

satellite_model(
    name='rdv.CUSTOMER_P_S',
    parent_hash_key='hk_customer_h',
    hash_diff='hd_CUSTOMER_P_S',
    payload=['C_NAME', 'C_ADDRESS', 'C_PHONE'],
    source_schema='stage',
    source_table='stg__tpch__customer',
)
