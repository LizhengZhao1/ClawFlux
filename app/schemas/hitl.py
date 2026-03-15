from app.schemas.common import APIModel


class SubmitUserInputRequest(APIModel):
    inputs: list[dict]
    actor: str = "user"


class SubmitApprovalRequest(APIModel):
    approvals: list[dict]
    actor: str = "user"
