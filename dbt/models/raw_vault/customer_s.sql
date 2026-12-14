{{ config(materialized='incremental', tags=['satellite', 'raw_vault']) }}

{%- set yaml_metadata -%}
parent_hashkey: hk_customer_h
src_hashdiff: hd_customer_s
src_payload:
    - c_name
    - c_address
    - c_phone
    - c_mktsegment
source_model: stg_customer
{%- endset -%}

{{ datavault4dbt.sat_v0(yaml_metadata=yaml_metadata) }}
