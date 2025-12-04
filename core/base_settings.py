import logging
import os
from dataclasses import field

from pydantic_settings import BaseSettings


class CalculatorSettings(BaseSettings):
    openapi_docs_title: str = "Education Cost Calculator"
    openapi_docs_description: str = "This tool is for calculating the education cost for the students."
    allow_headers: list = field(default_factory=lambda: ["*"])
    allow_methods: list = field(default_factory=lambda: ["*"])
    cors_origins: list = field(default_factory=lambda: ["*"])
    expose_headers: list = field(default_factory=lambda: ["*"])
    log_level: int =    logging.DEBUG

    DATABASE_URL:str = os.environ.get("DATABASE_URL")
    #Cost Calculation
    tuition_college: float = os.environ.get("TUITION_COLLEGE", 20000)
    tuition_university: float = os.environ.get("TUITION_UNIVERSITY", 30000)
    accommodation_cost_year1: float = os.environ.get("ACCOMMODATION_COST_YEAR1", 5000)
    accommodation_cost_year2_4: float = os.environ.get("ACCOMMODATION_COST_YEAR2_4", 4000)
    food_cost_year1: float = os.environ.get("FOOD_COST_YEAR1", 3000)
    food_cost_year2_4: float = os.environ.get("FOOD_COST_YEAR2_4", 2000)
    other_cost: float = os.environ.get("OTHER_COST", 1000)

    tuition_rate: float = os.environ.get("TUITION_RATE", 0.1)
    accommodation_rate: float = os.environ.get("ACCOMMODATION_RATE", 0.2)
    food_rate: float = os.environ.get("FOOD_RATE", 0.3)
    other_rate: float = os.environ.get("OTHER_RATE", 0.015)
    whitelisted_ips: list = field(default_factory=lambda: ["103.149.154.155", "52.228.60.214", "4.206.105.157"])
    API_KEY: str = os.environ.get("API_KEY")


app_settings = CalculatorSettings()