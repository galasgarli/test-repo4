{{ config(materialized='view', tags=['staging', 'tpch']) }}

{%- set yaml_metadata -%}
source_model:
    tpch: customer
ldts: load_date
rsrc: '!tpch.customer'
hashed_columns:
    hk_customer_h:
        - c_custkey
    hd_customer_s:
        is_hashdiff: true
        columns:
            - c_name
            - c_address
            - c_phone
            - c_mktsegment
{%- endset -%}

{{ datavault4dbt.stage(yaml_metadata=yaml_metadata) }}
