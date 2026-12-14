{{ config(materialized='incremental', tags=['hub', 'raw_vault']) }}

{%- set yaml_metadata -%}
source_models:
    - name: stg_orders
hashkey: hk_order_h
business_keys:
    - o_orderkey
{%- endset -%}

{{ datavault4dbt.hub(yaml_metadata=yaml_metadata) }}
