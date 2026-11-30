CREATE TABLE demonstrations (
    code text PRIMARY KEY, alignment bigint NOT NULL REFERENCES alignments(id), view_angle text NOT NULL
      CHECK(view_angle IN('near','oblique')), observed_symbol text NOT NULL CHECK(observed_symbol IN('green_disc','amber_bar')),
    contrast real NOT NULL CHECK(contrast BETWEEN 0 AND 1), luminous_ratio real NOT NULL CHECK(luminous_ratio BETWEEN 0 AND 1),
    backscatter real NOT NULL CHECK(backscatter BETWEEN 0 AND 1), physical_capture text NOT NULL UNIQUE,
    witnessed_by text NOT NULL
);
CREATE TABLE geometry_reviews (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, demo text NOT NULL REFERENCES demonstrations(code),
    classified jsonb NOT NULL, sample_sha256 char(64) NOT NULL
);
