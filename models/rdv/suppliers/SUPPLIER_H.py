from datavault4sqlmesh import hub_model

hub_model(
    name='rdv.SUPPLIER_H',
    hashkey='HK_SUPPLIER_H',
    business_keys=['S_SUPPKEY'],
    source_schema='stage',
    source_table='stg__tpch__supplier',
)
