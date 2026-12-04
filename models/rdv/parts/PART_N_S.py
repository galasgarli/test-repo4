from datavault4sqlmesh import satellite_model

satellite_model(
    name='rdv.PART_N_S',
    parent_hash_key='HK_PART_H',
    hash_diff='hd_PART_N_S',
    payload=['P_NAME', 'P_MFGR', 'P_BRAND', 'P_TYPE', 'P_SIZE', 'P_CONTAINER', 'P_RETAILPRICE', 'P_COMMENT'],
    source_schema='stage',
    source_table='stg__tpch__part',
)
