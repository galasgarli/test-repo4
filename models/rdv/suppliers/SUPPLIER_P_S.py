from datavault4sqlmesh import satellite_model

satellite_model(
    name='rdv.SUPPLIER_P_S',
    parent_hash_key='HK_SUPPLIER_H',
    hash_diff='hd_SUPPLIER_P_S',
    payload=['S_NAME', 'S_ADDRESS', 'S_PHONE'],
    source_schema='stage',
    source_table='stg__tpch__supplier',
)
