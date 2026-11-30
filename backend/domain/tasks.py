"""Local simulated display visibility worker."""
from core.errors import DomainError
from domain.visibility import run as classify


def run(conn,kind,payload):
    if kind=="check_backlight":
        return classify(conn,payload["demo"])
    raise DomainError(422,"Unexpected display task")
