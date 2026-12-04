from datavault4sqlmesh import hub_model

hub_model(
    name='rdv.PART_H',
    hashkey='HK_PART_H',
    business_keys=['P_PARTKEY'],
    source_schema='stage',
    source_table='stg__tpch__part',
)
