"""Measure independent near and oblique viewing proofs."""
from typing import Annotated, Literal

from pydantic import BaseModel, Field

from core.errors import DomainError
from domain import display_book

Ratio=Annotated[float,Field(ge=0,le=1,allow_inf_nan=False)]
Features=("contrast","luminous_ratio","backscatter")


class Optics(BaseModel):
    contrast: Ratio
    luminous_ratio: Ratio
    backscatter: Ratio


class History(Optics):
    code: str = Field(pattern=display_book.Code)
    clear: bool


class Demo(Optics):
    code: str = Field(pattern=display_book.Code)
    mount: int = Field(gt=0)
    view_angle: Literal["near","oblique"]
    observed_symbol: display_book.Symbol
    physical_capture: str = Field(pattern=display_book.Code)


def reference(conn,body):
    return conn.execute("INSERT INTO reference_visibility VALUES(%s,%s,%s,%s,%s) RETURNING *",
                        (body.code,body.contrast,body.luminous_ratio,body.backscatter,body.clear)).fetchone()


def observe(conn,code,body,actor):
    display_book.get(conn,code,lock=True)
    mount=display_book.current(conn,code)
    if mount["id"]!=body.mount:
        raise DomainError(409,"Demonstration must use the current physical alignment")
    if conn.execute("SELECT 1 FROM exhibition_clearances WHERE alignment=%s",(body.mount,)).fetchone():
        raise DomainError(409,"Cleared alignment has an immutable replay sheet")
    return conn.execute(
        "INSERT INTO demonstrations VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s) RETURNING *",
        (body.code,body.mount,body.view_angle,body.observed_symbol,body.contrast,
         body.luminous_ratio,body.backscatter,body.physical_capture,actor),
    ).fetchone()


def get(conn,code):
    row=conn.execute("SELECT * FROM demonstrations WHERE code=%s",(code,)).fetchone()
    if row is None:
        raise DomainError(404,"Exhibition demonstration evidence not found")
    return row
