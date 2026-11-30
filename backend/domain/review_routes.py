"""Queue backlight tests and approve the witnessed museum replay."""
from fastapi import APIRouter, Depends

from core.access import allow
from core.db import transaction
from core.jobs import enqueue
from domain import clearances, observations, visibility

router=APIRouter(tags=["Backlight and replay certificate"])


@router.post("/visibility-references",status_code=201)
def sample(body:observations.History,_actor=Depends(allow("admin"))):
    with transaction() as conn:
        return observations.reference(conn,body)


@router.post("/demonstrations/{ref}/review",status_code=202)
def queue(ref:str,_actor=Depends(allow("operator","admin"))):
    with transaction() as conn:
        observations.get(conn,ref)
        return enqueue(conn,"check_backlight",{"demo":ref})


@router.get("/reviews/{ident}")
def read_review(ident:int,_actor=Depends(allow())):
    with transaction() as conn:
        return visibility.get(conn,ident)


@router.post("/displays/{code}/clearance",status_code=201)
def sign(code:str,body:clearances.Issue,actor=Depends(allow("admin"))):
    with transaction() as conn:
        return clearances.sign(conn,code,body,actor["username"])


@router.get("/displays/{code}/clearance")
def read_clearance(code:str,_actor=Depends(allow())):
    with transaction() as conn:
        return clearances.latest(conn,code)
