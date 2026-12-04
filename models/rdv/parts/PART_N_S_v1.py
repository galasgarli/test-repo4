from datavault4sqlmesh import satellite_v1_model

satellite_v1_model(
    name='rdv.PART_N_S_v1',
    parent_hash_key='HK_PART_H',
    hash_diff='hd_PART_N_S',
    payload=['P_NAME', 'P_MFGR', 'P_BRAND', 'P_TYPE', 'P_SIZE', 'P_CONTAINER', 'P_RETAILPRICE', 'P_COMMENT'],
    sat_v0_table='part_n_s',
    sat_v0_schema='rdv',
)
