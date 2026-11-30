"""Sign one museum version only when both actual viewing angles pass."""
from pydantic import BaseModel, Field

from core.errors import DomainError
from domain import display_book, observations, visibility


class Issue(BaseModel):
    stamp: str = Field(pattern=display_book.Code)
    near_review: int = Field(gt=0)
    oblique_review: int = Field(gt=0)


def require(conn,index,axis,mount,expected,supervisor):
    review=visibility.get(conn,index)
    demo=observations.get(conn,review["demo"])
    if demo["alignment"]!=mount or demo["view_angle"]!=axis:
        raise DomainError(409,"Both viewing proofs must match current alignment and exact angle")
    if demo["observed_symbol"]!=expected or not review["classified"]["visible"]:
        raise DomainError(409,"Observed symbol or backlit visibility still fails")
    if demo["witnessed_by"]==supervisor:
        raise DomainError(409,"Demonstration and signature require independent clerks")
    return demo


def sign(conn,code,record,actor):
    display=display_book.get(conn,code,lock=True)
    mount=display_book.current(conn,code)
    if mount["aligned_by"]==actor:
        raise DomainError(409,"The alignment technician cannot certify this demo")
    for axis,index in (("near",record.near_review),("oblique",record.oblique_review)):
        require(conn,index,axis,mount["id"],display["symbol"],actor)
    return conn.execute(
        "INSERT INTO exhibition_clearances(alignment,stamp,near_review,oblique_review,signed_by) "
        "VALUES(%s,%s,%s,%s,%s) RETURNING *",
        (mount["id"],record.stamp,record.near_review,record.oblique_review,actor),
    ).fetchone()


def latest(conn,code):
    row=conn.execute(
        "SELECT c.*,a.display,a.signal_chip FROM exhibition_clearances c JOIN alignments a ON c.alignment=a.id "
        "WHERE a.display=%s ORDER BY c.alignment DESC LIMIT 1",(code,),
    ).fetchone()
    if row is None:
        raise DomainError(404,"Exhibition clearance not yet signed")
    current=display_book.current(conn,code)
    return dict(row,is_current=row["alignment"]==current["id"])
