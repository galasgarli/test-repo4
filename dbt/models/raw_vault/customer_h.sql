{{ config(materialized='incremental', tags=['hub', 'raw_vault']) }}

{%- set yaml_metadata -%}
source_models:
    - name: stg_customer
hashkey: hk_customer_h
business_keys:
    - c_custkey
{%- endset -%}

{{ datavault4dbt.hub(yaml_metadata=yaml_metadata) }}
