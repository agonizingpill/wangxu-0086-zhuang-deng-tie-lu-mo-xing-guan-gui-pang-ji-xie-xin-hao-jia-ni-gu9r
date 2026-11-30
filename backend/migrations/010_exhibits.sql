CREATE TABLE track_displays (
    code text PRIMARY KEY, gallery text NOT NULL, model_track text NOT NULL, housing text NOT NULL UNIQUE,
    symbol text NOT NULL CHECK(symbol IN('green_disc','amber_bar'))
);
CREATE TABLE alignments (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY, display text NOT NULL REFERENCES track_displays(code),
    signal_chip text NOT NULL, mounting_ref text NOT NULL UNIQUE, aligned_by text NOT NULL
);
CREATE TABLE reference_visibility (
    code text PRIMARY KEY, contrast real NOT NULL CHECK(contrast BETWEEN 0 AND 1),
    luminous_ratio real NOT NULL CHECK(luminous_ratio BETWEEN 0 AND 1),
    backscatter real NOT NULL CHECK(backscatter BETWEEN 0 AND 1), clear boolean NOT NULL
);
