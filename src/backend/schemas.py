from typing import Literal, TypedDict

Status = Literal["ok", "invalid_input", "no_result", "refused", "error"]


class BackendResult(TypedDict):
    status: Status
    answer: str
    warning: str | None
    source: str | None