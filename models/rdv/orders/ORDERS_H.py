from datavault4sqlmesh import hub_model

hub_model(
    name='rdv.ORDERS_H',
    hashkey='HK_ORDERS_H',
    business_keys=['O_ORDERKEY'],
    source_schema='stage',
    source_table='stg__tpch__orders',
)
