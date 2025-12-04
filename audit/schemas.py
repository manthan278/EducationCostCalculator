from pydantic import BaseModel, ConfigDict
from typing import Dict, Any

class APIRequestResponseSchema(BaseModel):
    client_ip: str
    request_data: Dict[str, Any]
    response_data: Dict[str, Any]

    model_config = ConfigDict(from_attributes=True)
