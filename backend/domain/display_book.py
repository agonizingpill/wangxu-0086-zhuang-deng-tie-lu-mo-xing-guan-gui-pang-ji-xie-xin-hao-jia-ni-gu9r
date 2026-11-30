"""Exhibition model fixture register and successive physical alignments."""
from typing import Literal

from pydantic import BaseModel, Field

from core.errors import DomainError

Code = r"^[A-Z0-9-]{3,28}$"
Symbol = Literal["green_disc","amber_bar"]


class Fixture(BaseModel):
    code: str = Field(pattern=Code)
    gallery: str = Field(min_length=3,max_length=70)
    model_track: str = Field(pattern=Code)
    housing: str = Field(pattern=Code)
    symbol: Symbol


class Align(BaseModel):
    housing: str = Field(pattern=Code)
    signal_chip: str = Field(pattern=Code)
    mounting_ref: str = Field(pattern=Code)


def register(conn,body):
    return conn.execute("INSERT INTO track_displays VALUES(%s,%s,%s,%s,%s) RETURNING *",
                        (body.code,body.gallery,body.model_track,body.housing,body.symbol)).fetchone()


def get(conn, code, *, lock=False):
    sql="SELECT * FROM track_displays WHERE code=%s"
    row=conn.execute(sql+(" FOR UPDATE" if lock else ""),(code,)).fetchone()
    if row is None:
        raise DomainError(404,"Model railway display not found")
    return row


def mount(conn, code, body, actor):
    fixture=get(conn,code,lock=True)
    if fixture["housing"]!=body.housing:
        raise DomainError(409,"Mounted signal housing differs from this physical exhibit")
    return conn.execute(
        "INSERT INTO alignments(display,signal_chip,mounting_ref,aligned_by) VALUES(%s,%s,%s,%s) RETURNING *",
        (code,body.signal_chip,body.mounting_ref,actor),
    ).fetchone()


def current(conn, code):
    row=conn.execute("SELECT * FROM alignments WHERE display=%s ORDER BY id DESC LIMIT 1",(code,)).fetchone()
    if row is None:
        raise DomainError(409,"No physical alignment for this exhibit")
    return row
