from datavault4sqlmesh import stage_model

stage_model(
    name='stage.stg__source__customer',
    source_table='customer',
    source_schema='schema',
    derived_columns={
        'bk_customer_h': 'c_custkey',
        'ldts': 'sysdate()',
        'rsrc': "'source'",
    },
    hashed_columns={
        'hk_customer_h': ['c_custkey'],
    },
    column_overrides={
        'C_ACCTBAL': 'NUMBER(12,2)',
        'C_ADDRESS': 'VARCHAR(40)',
        'C_COMMENT': 'VARCHAR(117)',
        'C_CUSTKEY': 'NUMBER(38,0)',
        'C_MKTSEGMENT': 'VARCHAR(10)',
        'C_NAME': 'VARCHAR(25)',
        'C_NATIONKEY': 'NUMBER(38,0)',
        'C_PHONE': 'VARCHAR(15)',
    },
)
