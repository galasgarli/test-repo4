from datavault4sqlmesh import satellite_v1_model

satellite_v1_model(
    name='rdv.PART_SUPPLIER_N_S_v1',
    parent_hash_key='HK_PART_SUPPLIER_L',
    hash_diff='hd_PART_SUPPLIER_N_S',
    payload=['PS_AVAILQTY', 'PS_SUPPLYCOST', 'PS_COMMENT'],
    sat_v0_table='part_supplier_n_s',
    sat_v0_schema='rdv',
)
