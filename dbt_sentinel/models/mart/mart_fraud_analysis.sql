{{ config(materialized='table') }}

with silver_transactions as (
    select * from {{ ref('stg_transactions') }}
),

windowed_metrics as (
    select
        *,
        -- Track the transaction that occurred directly before this one for the same user
        lag(transaction_at) over (partition by user_id order by transaction_at) as prev_transaction_at,
        lag(terminal_country) over (partition by user_id order by transaction_at) as prev_terminal_country,
        
        -- Calculate the exact time gap in seconds between consecutive transactions using Presto syntax
        to_unixtime(transaction_at) - to_unixtime(lag(transaction_at) over (partition by user_id order by transaction_at)) as time_delta_seconds
    from silver_transactions
),

risk_scoring as (
    select
        *,
        -- Flag Advanced Pattern A: User hammering transactions under 30 seconds apart (Velocity Spike)
        case 
            when time_delta_seconds is not null and time_delta_seconds <= 30 then 1 
            else 0 
        end as is_velocity_anomaly,

        -- Flag Advanced Pattern B: Location switch with zero time for travel (Speed of Light breach)
        case 
            when terminal_country <> prev_terminal_country and time_delta_seconds <= 600 then 1 -- Under 10 minutes change
            else 0 
        end as is_geo_anomaly
    from windowed_metrics
)

select
    transaction_id,
    user_id,
    transaction_at,
    amount_inr,
    merchant_category,
    terminal_country,
    device_os,
    network_ip,
    edge_risk_score,
    is_edge_flagged,
    time_delta_seconds,
    is_velocity_anomaly,
    is_geo_anomaly,
    
    -- Composite Risk Engine calculation
    case 
        when is_edge_flagged = 1 or is_velocity_anomaly = 1 or is_geo_anomaly = 1 then 1
        else 0
    end as is_final_fraud_suspect
from risk_scoring