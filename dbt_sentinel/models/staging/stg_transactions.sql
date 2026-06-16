{{ config(materialized='view') }}

with source_data as (
    select * from {{ source('bronze', 'raw_transactions') }}
)

select
    -- Primary Keys & Identifiers
    cast(transaction_id as varchar) as transaction_id,
    cast(user_id as varchar) as user_id,
    
    -- Timestamps (Parsing ISO-8601 strings and casting to zone-less timestamp for Hive compatibility)
    cast(from_iso8601_timestamp(timestamp) as timestamp) as transaction_at,
    cast(from_iso8601_timestamp(ingested_at) as timestamp) as ingested_at,
    
    -- Transaction Financial Metrics
    cast(amount as double) as amount_inr,
    cast(currency as varchar) as currency_code,
    
    -- Categorical Attributes
    cast(merchant_category as varchar) as merchant_category,
    cast(location as varchar) as terminal_country,
    cast(device_type as varchar) as device_os,
    cast(ip_address as varchar) as network_ip,
    
    -- Early Edge Ingestion Flags
    cast(risk_score as integer) as edge_risk_score,
    cast(is_flagged as integer) as is_edge_flagged,
    cast(heuristic_flags as varchar) as edge_heuristic_flags

from source_data