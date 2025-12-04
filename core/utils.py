def future_value(present_value: float, inflation_rate: float, years: int) -> float:
    """
    Calculate the future value of a present amount of money given an inflation rate and number of years.

    Args:
        present_value (float): The current amount of money.
        inflation_rate (float): The annual inflation rate.
        years (int): The number of years into the future.

    Returns:
        float: The future value of the present amount of money.
    """
    calculated_value = present_value * ((1 + inflation_rate) ** years)
    return round(calculated_value, 3)