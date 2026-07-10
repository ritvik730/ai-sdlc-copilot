from pydantic import BaseModel

class ArchitectureOutput(BaseModel):
    system_overview: str
    high_level_architecture: str
    architecture_style: str
    system_components: list[str]
    technology_stack: TechnologyStack
    component_interactions: ComponentInteraction
    scalability_considerations: list[str]
    security_considerations: list[str]
    database_recommendation: str
    api_strategy: str
    deployment_recommendation: str

class ComponentInteraction(BaseModel):
    source: str
    destination: str
    description: str

class TechnologyStack(BaseModel):
    backend: str
    frontend: str
    database: str
    cache: str | None = None
    messaging: str | None = None
    authentication: str
    deployment: str