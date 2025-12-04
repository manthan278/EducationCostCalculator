from audit import schemas, models

def create_education_report(db, client_ip: str, request_data: dict, response_data: dict):
    validated_data = schemas.APIRequestResponseSchema(
        client_ip=client_ip,
        request_data=request_data,
        response_data=response_data
    )

    data = validated_data.dict()
    request_data = data["request_data"]
    response_data = data["response_data"]

    # Extract the nested dictionaries from the JSON response
    tuition = response_data["tuition"]
    accommodation = response_data["accommodation"]
    food = response_data["food"]
    other = response_data["other"]
    annual_totals = response_data["annual_totals"]
    years_to_education = response_data["years_to_education"]

    # Sort the keys (excluding the "total" key) for each cost type.
    tuition_keys = sorted([k for k in tuition if k != "total"])
    accommodation_keys = sorted([k for k in accommodation if k != "total"])
    food_keys = sorted([k for k in food if k != "total"])
    other_keys = sorted([k for k in other if k != "total"])
    annual_totals_keys = sorted(annual_totals.keys())
    years_to_education_keys = sorted(years_to_education.keys())

    # For "2036,2037,2038,2039"
    education_years_str = ",".join(tuition_keys)

    report = models.EducationReport(
        client_ip=client_ip,
        age=request_data.get("age"),
        duration=response_data.get("duration"),
        tuition_year1=tuition[tuition_keys[0]],
        tuition_year2=tuition[tuition_keys[1]],
        tuition_year3=tuition[tuition_keys[2]],
        tuition_year4=tuition[tuition_keys[3]],
        tuition_total=tuition["total"],
        accommodation_year1=accommodation[accommodation_keys[0]],
        accommodation_year2=accommodation[accommodation_keys[1]],
        accommodation_year3=accommodation[accommodation_keys[2]],
        accommodation_year4=accommodation[accommodation_keys[3]],
        accommodation_total=accommodation["total"],
        food_year1=food[food_keys[0]],
        food_year2=food[food_keys[1]],
        food_year3=food[food_keys[2]],
        food_year4=food[food_keys[3]],
        food_total=food["total"],
        other_year1=other[other_keys[0]],
        other_year2=other[other_keys[1]],
        other_year3=other[other_keys[2]],
        other_year4=other[other_keys[3]],
        other_total=other["total"],
        annual_total_year1=annual_totals[annual_totals_keys[0]],
        annual_total_year2=annual_totals[annual_totals_keys[1]],
        annual_total_year3=annual_totals[annual_totals_keys[2]],
        annual_total_year4=annual_totals[annual_totals_keys[3]],
        years_to_education_year1=years_to_education[years_to_education_keys[0]],
        years_to_education_year2=years_to_education[years_to_education_keys[1]],
        years_to_education_year3=years_to_education[years_to_education_keys[2]],
        years_to_education_year4=years_to_education[years_to_education_keys[3]],
        education_years=education_years_str,
        overall_total=response_data.get("overall_totals")
    )

    db.add(report)
    db.commit()
    db.refresh(report)
    return report

