from datavault4sqlmesh import satellite_v1_model

satellite_v1_model(
    name='rdv.SUPPLIER_N_S_v1',
    parent_hash_key='HK_SUPPLIER_H',
    hash_diff='hd_SUPPLIER_N_S',
    payload=['S_NATIONKEY', 'S_ACCTBAL', 'S_COMMENT'],
    sat_v0_table='supplier_n_s',
    sat_v0_schema='rdv',
)
