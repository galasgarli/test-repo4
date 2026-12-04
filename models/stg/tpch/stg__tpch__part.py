from datavault4sqlmesh import stage_model

stage_model(
    name='stage.stg__tpch__part',
    source_table='part',
    source_schema='tpch_sf1',
    derived_columns={
        'ldts': 'sysdate()',
        'rsrc': "'TPCH.PART'",
    },
    hashed_columns={
        'HK_PART_H': ['p_partkey'],
        'hd_PART_N_S': {
            'is_hashdiff': True,
            'columns': ['p_name', 'p_mfgr', 'p_brand', 'p_type', 'p_size', 'p_container', 'p_retailprice', 'p_comment'],
        },
    },
)
