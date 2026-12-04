from datavault4sqlmesh import satellite_model

satellite_model(
    name='rdv.PART_SUPPLIER_N_S',
    parent_hash_key='HK_PART_SUPPLIER_L',
    hash_diff='hd_PART_SUPPLIER_N_S',
    payload=['PS_AVAILQTY', 'PS_SUPPLYCOST', 'PS_COMMENT'],
    source_schema='stage',
    source_table='stg__tpch__partsupp',
)
