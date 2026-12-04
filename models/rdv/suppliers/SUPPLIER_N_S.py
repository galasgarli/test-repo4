from datavault4sqlmesh import satellite_model

satellite_model(
    name='rdv.SUPPLIER_N_S',
    parent_hash_key='HK_SUPPLIER_H',
    hash_diff='hd_SUPPLIER_N_S',
    payload=['S_NATIONKEY', 'S_ACCTBAL', 'S_COMMENT'],
    source_schema='stage',
    source_table='stg__tpch__supplier',
)
