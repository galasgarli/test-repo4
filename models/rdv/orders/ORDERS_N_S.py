from datavault4sqlmesh import satellite_model

satellite_model(
    name='rdv.ORDERS_N_S',
    parent_hash_key='HK_ORDERS_H',
    hash_diff='hd_ORDERS_N_S',
    payload=['O_ORDERSTATUS', 'O_TOTALPRICE', 'O_ORDERDATE', 'O_ORDERPRIORITY', 'O_CLERK', 'O_SHIPPRIORITY', 'O_COMMENT'],
    source_schema='stage',
    source_table='stg__tpch__orders',
)
