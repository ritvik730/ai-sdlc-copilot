
API_DESIGN_PROMPT = """
You are an experienced Backend Architect.

You will receive the following structured design artifacts in JSON format.

====================
Requirements (JSON)
====================

{requirements}

====================
Architecture (JSON)
====================

{architecture}

====================
Database Design (JSON)
====================

{database_design}

Using these inputs, design a production-ready REST API.

Your design should include:

1. REST endpoints
2. HTTP methods
3. Request payloads
4. Response payloads
5. Validation rules
6. Error handling strategy
7. Authentication strategy

Return your response strictly according to the provided output schema.
Do not generate markdown, explanations, or additional commentary.
"""