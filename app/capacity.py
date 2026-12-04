from dataclasses import dataclass


@dataclass(frozen=True)
class Load:
    users: int = 10000
    daily_active_share: float = 0.2
    questions_per_active_user: float = 5
    peak_hour_share: float = 0.15
    burst_factor: float = 5
    input_tokens: int = 3000
    output_tokens: int = 500
    model_seconds: float = 2.0
    cache_hit_share: float = 0.0
    price_input_per_million: float = 0.3
    price_output_per_million: float = 2.5


def estimate(load: Load) -> dict[str, float]:

    questions = (
        load.users
        * load.daily_active_share
        * load.questions_per_active_user
    )

    peak = questions * load.peak_hour_share / 3600
    burst = peak * load.burst_factor

    calls = questions * (1 - load.cache_hit_share)

    input_tokens = calls * load.input_tokens
    output_tokens = calls * load.output_tokens

    cost_day = (
        input_tokens * load.price_input_per_million
        + output_tokens * load.price_output_per_million
    ) / 1_000_000

    return {
        "questions_per_day": questions,
        "average_per_second": questions / 86400,
        "peak_per_second": peak,
        "burst_per_second": burst,
        "model_calls_in_flight": (
            burst * (1 - load.cache_hit_share) * load.model_seconds
        ),
        "input_tokens_per_day": input_tokens,
        "output_tokens_per_day": output_tokens,
        "model_cost_per_day": cost_day,
        "model_cost_per_month": cost_day * 30,
    }


def price_per_user(
    model_month: float,
    fixed_month: float,
    users: int,
    gross_margin: float
) -> dict[str, float]:

    if users <= 0:
        raise ValueError("Users must be greater than zero")

    if not 0 <= gross_margin < 1:
        raise ValueError("Invalid gross margin")

    cost_per_user = (model_month + fixed_month) / users
    price_per_user = cost_per_user / (1 - gross_margin)

    return {
        "cost_per_user": cost_per_user,
        "price_per_user": price_per_user,
    }