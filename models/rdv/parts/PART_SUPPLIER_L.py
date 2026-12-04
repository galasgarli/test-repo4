from datavault4sqlmesh import link_model

link_model(
    name='rdv.PART_SUPPLIER_L',
    link_hash_key='HK_PART_SUPPLIER_L',
    foreign_hash_keys=['HK_PART_H', 'HK_SUPPLIER_H'],
    source_schema='stage',
    source_table='stg__tpch__partsupp',
)
