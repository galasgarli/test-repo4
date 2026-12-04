from datavault4sqlmesh import satellite_v1_model

satellite_v1_model(
    name='rdv.ORDERS_N_S_v1',
    parent_hash_key='HK_ORDERS_H',
    hash_diff='hd_ORDERS_N_S',
    payload=['O_ORDERSTATUS', 'O_TOTALPRICE', 'O_ORDERDATE', 'O_ORDERPRIORITY', 'O_CLERK', 'O_SHIPPRIORITY', 'O_COMMENT'],
    sat_v0_table='orders_n_s',
    sat_v0_schema='rdv',
)
