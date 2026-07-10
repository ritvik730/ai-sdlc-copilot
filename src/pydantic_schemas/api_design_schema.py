from pydantic import BaseModel

class ApiEndpoint(BaseModel):
    method: str
    path: str
    description: str

class ApiDesignOutput(BaseModel):
    base_url: str
    endpoints: list[ApiEndpoint]
    authentication: str
    request_response_format: str
    error_handling_strategy: str