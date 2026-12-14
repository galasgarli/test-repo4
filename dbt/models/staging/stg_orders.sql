{{ config(materialized='view', tags=['staging', 'tpch']) }}

{%- set yaml_metadata -%}
source_model:
    tpch: orders
ldts: load_date
rsrc: '!tpch.orders'
hashed_columns:
    hk_order_h:
        - o_orderkey
    hk_customer_h:
        - o_custkey
    hk_customer_order_l:
        - o_custkey
        - o_orderkey
    hd_order_s:
        is_hashdiff: true
        columns:
            - o_orderstatus
            - o_totalprice
            - o_orderdate
{%- endset -%}

{{ datavault4dbt.stage(yaml_metadata=yaml_metadata) }}
