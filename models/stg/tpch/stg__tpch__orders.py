from datavault4sqlmesh import stage_model

stage_model(
    name='stage.stg__tpch__orders',
    source_table='orders',
    source_schema='tpch_sf1',
    derived_columns={
        'ldts': 'sysdate()',
        'rsrc': "'TPCH.ORDERS'",
    },
    hashed_columns={
        'HK_ORDERS_H': ['o_orderkey'],
        'HK_ORDERS_CUSTOMERS_L': ['o_orderkey'],
        'hd_ORDERS_N_S': {
            'is_hashdiff': True,
            'columns': ['o_orderstatus', 'o_totalprice', 'o_orderdate', 'o_orderpriority', 'o_clerk', 'o_shippriority', 'o_comment'],
        },
    },
)
