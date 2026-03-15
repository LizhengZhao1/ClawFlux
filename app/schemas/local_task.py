from pydantic import Field

from app.schemas.common import APIModel


class FileOrganizationRequest(APIModel):
    title: str
    goal: str
    target_path: str = Field(..., description="Target directory path")


class DocumentSummaryRequest(APIModel):
    title: str
    goal: str
    target_path: str = Field(..., description="Target directory path")


class RepoDiagnosisRequest(APIModel):
    title: str
    goal: str
    repo_path: str = Field(..., description="Repository path")
