from datavault4sqlmesh import stage_model

stage_model(
    name='stage.stg__tpch__lineitem',
    source_table='lineitem',
    source_schema='tpch_sf1',
    derived_columns={
        'ldts': 'sysdate()',
        'rsrc': "'TPCH.LINEITEM'",
    },
    hashed_columns={
        'HK_ORDERS_H': ['l_orderkey'],
        'HK_PART_H': ['l_partkey'],
        'HK_SUPPLIER_H': ['l_suppkey'],
    },
)
