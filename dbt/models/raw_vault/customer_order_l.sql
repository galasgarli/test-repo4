{{ config(materialized='incremental', tags=['link', 'raw_vault']) }}

{%- set yaml_metadata -%}
source_models: stg_orders
link_hashkey: hk_customer_order_l
foreign_hashkeys:
    - hk_customer_h
    - hk_order_h
{%- endset -%}

{{ datavault4dbt.link(yaml_metadata=yaml_metadata) }}
