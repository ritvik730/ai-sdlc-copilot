from pydantic import BaseModel

class DeveloperOutput(BaseModel):
    project_structure: list[str]
    entities: list[str]
    repositories: list[str]
    services: list[str]
    controllers: list[str]
    exception_handling: str
    validation_strategy: str
    security_configuration: str
    implementation_notes: list[str]