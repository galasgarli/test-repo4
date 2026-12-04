from datavault4sqlmesh import link_model

link_model(
    name='rdv.ORDERS_CUSTOMERS_L',
    link_hash_key='HK_ORDERS_CUSTOMERS_L',
    foreign_hash_keys=['HK_ORDERS_H', 'HK_CUSTOMER_H'],
    source_schema='stage',
    source_table='stg__tpch__orders',
)
