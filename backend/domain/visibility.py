"""Fit a nonlinear visibility boundary from historical synthetic bench samples."""
from hashlib import sha256
import json

from psycopg.types.json import Jsonb
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC

from core.errors import DomainError
from domain import observations


def values(row):
    return [row[metric] for metric in observations.Features]


def run(conn,code):
    readings=observations.get(conn,code)
    history=conn.execute("SELECT * FROM reference_visibility ORDER BY code").fetchall()
    marks=[item["clear"] for item in history]
    if len(history)<24 or min(sum(marks),len(marks)-sum(marks))<6:
        raise DomainError(409,"Visibility training needs 24 references and six in each class")
    pipeline=make_pipeline(StandardScaler(),SVC(C=2.75,kernel="rbf"))
    pipeline.fit([values(item) for item in history],marks)
    distance=float(pipeline.decision_function([values(readings)])[0])
    conclusion={"visible":bool(pipeline.predict([values(readings)])[0]),"margin":round(distance,6),
                "support_vectors":int(pipeline[-1].n_support_.sum()),"reference_count":len(history)}
    fingerprint=sha256(json.dumps(history,sort_keys=True).encode()).hexdigest()
    return conn.execute(
        "INSERT INTO geometry_reviews(demo,classified,sample_sha256) VALUES(%s,%s,%s) RETURNING *",
        (code,Jsonb(conclusion),fingerprint),
    ).fetchone()


def get(conn, ident):
    row=conn.execute("SELECT * FROM geometry_reviews WHERE id=%s",(ident,)).fetchone()
    if row is None:
        raise DomainError(404,"Demonstration model report not found")
    return row
