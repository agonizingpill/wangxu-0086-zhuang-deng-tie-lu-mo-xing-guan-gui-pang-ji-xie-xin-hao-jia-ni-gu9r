"""Maintain museum exhibit fixtures and demonstrate the exact mounted sign."""
from fastapi import APIRouter, Depends

from core.access import allow
from core.db import transaction
from domain import display_book, observations

router=APIRouter(tags=["Model track display"])


@router.get("/displays")
def displays(_actor=Depends(allow())):
    with transaction() as conn:
        return conn.execute("SELECT * FROM track_displays ORDER BY code").fetchall()


@router.post("/displays",status_code=201)
def fixture(body:display_book.Fixture,_actor=Depends(allow("admin"))):
    with transaction() as conn:
        return display_book.register(conn,body)


@router.post("/displays/{code}/alignments",status_code=201)
def alignment(code:str,body:display_book.Align,actor=Depends(allow("operator","admin"))):
    with transaction() as conn:
        return display_book.mount(conn,code,body,actor["username"])


@router.post("/displays/{code}/demonstrations",status_code=201)
def demo(code:str,body:observations.Demo,actor=Depends(allow("operator","admin"))):
    with transaction() as conn:
        return observations.observe(conn,code,body,actor["username"])


@router.get("/demonstrations/{ref}")
def evidence(ref:str,_actor=Depends(allow())):
    with transaction() as conn:
        return observations.get(conn,ref)
