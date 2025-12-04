from datetime import datetime
from typing import Optional

from fastapi import APIRouter, Request, Depends, BackgroundTasks
from sqlalchemy.orm import Session

from api.endpoints.schemas import CostInput, CostOutput, EducationRequest
from api.endpoints.schemas.schema import Costs, InflationRates
from core.dependencies import VerifyUserToken, get_db

from audit.crud import create_education_report
from core import logger, app_settings
from core.utils import future_value

calculator_router = APIRouter()
verify_token = VerifyUserToken()

async def calculate(request_input: CostInput) -> CostOutput:
    cost_output = CostOutput(
        duration=request_input.duration,
        tuition={},
        accommodation={},
        food={},
        other={},
        annual_totals={},
        years_to_education=request_input.years_to_education,
        overall_totals=0.0,
    )
    index = 0
    for year_key, value in request_input.years_to_education.items():
        index += 1
        cost_output.tuition.update({str(year_key): future_value(
            request_input.costs.tuition_college if request_input.duration == 2 else request_input.costs.tuition_university,
            request_input.inflation_rates.tuition,
            request_input.years_to_education.get(year_key)
        )})
        cost_output.accommodation.update({str(year_key): future_value(
            request_input.costs.accommodation_cost_year1 if index == 1 else request_input.costs.accommodation_cost_year2_4,
            request_input.inflation_rates.accommodation,
            request_input.years_to_education.get(year_key)
        )})
        cost_output.food.update({str(year_key): future_value(
            request_input.costs.food_cost_year1 if index == 1 else request_input.costs.food_cost_year2_4,
            request_input.inflation_rates.food,
            request_input.years_to_education.get(year_key)
        )})
        cost_output.other.update({str(year_key): future_value(
            request_input.costs.other_cost,
            request_input.inflation_rates.other,
            request_input.years_to_education.get(year_key)
        )})

    # Calculating total costs
    cost_output.accommodation.update({'total': round(sum(cost_output.accommodation.values()), 2)})
    cost_output.tuition.update({'total': round(sum(cost_output.tuition.values()), 2)})
    cost_output.food.update({'total': round(sum(cost_output.food.values()), 2)})
    cost_output.other.update({'total': round(sum(cost_output.other.values()), 2)})
    cost_output.overall_totals = sum(
        [cost_output.accommodation['total'], cost_output.tuition['total'], cost_output.food['total'],
         cost_output.other['total']])
    cost_output.overall_totals = round(cost_output.overall_totals, 2)
    # Calculate annual total. It will be the sum of all costs from year 1 to year 4 from each category (tuition, accommodation, food, other)
    for year in request_input.years_to_education.keys():
        cost_output.annual_totals[str(year)] = round(
            cost_output.accommodation.get(str(year), 0) + cost_output.tuition.get(str(year), 0) + cost_output.food.get(
                str(year), 0) + cost_output.other.get(str(year), 0), 2)

    return cost_output


@calculator_router.post("/inbound-api/process", response_model=CostOutput, tags=["Calculator"])
async def process_request(
        request: EducationRequest,
        req: Request,
        background_tasks: BackgroundTasks,
        is_authenticated: Optional[str] = Depends(verify_token),
        db: Session = Depends(get_db),
):
    # Getting the Current year automatically. Also, if env variable named "YEAR" has been setup, it will be used.
    current_year = datetime.now().year
    years_to_education_start = 18 - request.age
    print("years_to_education_start",years_to_education_start, "current_year", current_year, "request.age", request.age)

    education_start_year = current_year + years_to_education_start
    education_duration = 4

    # Yearly calculations
    education_years = [education_start_year + i for i in range(education_duration)]
    years_to_education_years = {str(year): year - current_year for year in education_years}
    costs = Costs(**{
        "tuition_college": app_settings.tuition_college,
        "tuition_university": app_settings.tuition_university,
        "accommodation_cost_year1": app_settings.accommodation_cost_year1,
        "accommodation_cost_year2_4": app_settings.accommodation_cost_year2_4,
        "food_cost_year1": app_settings.food_cost_year1,
        "food_cost_year2_4": app_settings.food_cost_year2_4,
        "other_cost": app_settings.other_cost
    })
    inflation_rates = InflationRates(**{
        "tuition": app_settings.tuition_rate,
        "accommodation": app_settings.accommodation_rate,
        "food": app_settings.food_rate,
        "other": app_settings.other_rate
    })
    cost_input = CostInput(
        duration=education_duration,
        years_to_education=years_to_education_years,
        costs=costs,
        inflation_rates=inflation_rates
    )
    # Calculating the costs
    cost_output = await calculate(cost_input)
    background_tasks.add_task(
        create_education_report,
        db=db,
        client_ip=req.client.host,
        request_data=request.dict(),
        response_data=cost_output.dict()
    )

    # Logging request and response
    logger.warn(f"Request from {req.client.host}: {request.dict()} -> Response: {cost_output.dict()}")

    return cost_output
