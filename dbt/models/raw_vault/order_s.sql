{{ config(materialized='incremental', tags=['satellite', 'raw_vault']) }}

{%- set yaml_metadata -%}
parent_hashkey: hk_order_h
src_hashdiff: hd_order_s
src_payload:
    - o_orderstatus
    - o_totalprice
    - o_orderdate
source_model: stg_orders
{%- endset -%}

{{ datavault4dbt.sat_v0(yaml_metadata=yaml_metadata) }}
