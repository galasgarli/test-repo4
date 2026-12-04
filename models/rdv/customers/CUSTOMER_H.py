from datavault4sqlmesh import hub_model

hub_model(
    name='rdv.CUSTOMER_H',
    hashkey='hk_customer_h',
    business_keys=['bk_customer_h'],
    source_schema='stage',
    source_table='stg__source__customer',
)
