CREATE TABLE exhibition_clearances (
    alignment bigint PRIMARY KEY REFERENCES alignments(id), stamp text NOT NULL UNIQUE,
    near_review bigint NOT NULL REFERENCES geometry_reviews(id), oblique_review bigint NOT NULL REFERENCES geometry_reviews(id),
    signed_by text NOT NULL, signed_at timestamptz NOT NULL DEFAULT now()
);
