from pydantic import BaseModel, ConfigDict


class Job(BaseModel):
    model_config = ConfigDict(extra="forbid")
    company: str | None
    role: str | None
    duration: str | None


class Resume(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str | None
    education: list[str]
    skills: list[str]
    work_experience: list[Job]


PROMPT = (
    "Extract name, education, skills and work experience from the resume text. "
    "Use only facts in the text. If something is missing, use null or an empty list."
)

RESPONSE_FORMAT = {
    "type": "json_schema",
    "json_schema": {"name": "resume", "strict": True, "schema": Resume.model_json_schema()},
}
