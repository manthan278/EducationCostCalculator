from typing import Dict, Optional

from pydantic import BaseModel, field_validator

class Costs(BaseModel):
    tuition_college: float = 0.0
    tuition_university: float = 0.0
    accommodation_cost_year1: float = 0.0
    accommodation_cost_year2_4: float = 0.0
    food_cost_year1: float = 0.0
    food_cost_year2_4: float = 0.0
    other_cost: float = 0.0


class InflationRates(BaseModel):
    tuition: float = 0.0
    accommodation: float = 0.0
    food: float = 0.0
    other: float = 0.015


class CostInput(BaseModel):
    duration: int = 0
    years_to_education: dict
    costs: Costs
    inflation_rates: InflationRates


# Response Output model

class CostOutput(BaseModel):
    duration: Optional[int] = None
    tuition: Dict[str, float]
    accommodation: Dict[str, float]
    food: Dict[str, float]
    other: Dict[str, float]
    annual_totals: Dict[str, float]
    years_to_education: Dict[str, float]
    overall_totals: Optional[float] = None


class EducationRequest(BaseModel):
    age: int

    @field_validator("age")
    def validate_age(cls, value):
        if not isinstance(value, int) or value < 0 or value > 18:
            return 2  # Default value
        return value
