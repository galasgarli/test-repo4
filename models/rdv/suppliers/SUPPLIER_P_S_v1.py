from datavault4sqlmesh import satellite_v1_model

satellite_v1_model(
    name='rdv.SUPPLIER_P_S_v1',
    parent_hash_key='HK_SUPPLIER_H',
    hash_diff='hd_SUPPLIER_P_S',
    payload=['S_NAME', 'S_ADDRESS', 'S_PHONE'],
    sat_v0_table='supplier_p_s',
    sat_v0_schema='rdv',
)
