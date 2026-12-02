from fastapi import APIRouter
from pydantic import BaseModel
from services.command_service import process_command

router = APIRouter()


class CommandRequest(BaseModel):
    command: str


@router.post("/commands")
def execute_command(request: CommandRequest):
    response = process_command(request.command)

    return {
        "status": "success",
        "command": request.command,
        "response": response
    }