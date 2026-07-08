-- SQLite schema for Appetite Triage Assistant (flat-file artifact)
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS naics_records (
    naics_code TEXT PRIMARY KEY,
    naics_title TEXT,
    naics_description TEXT,
    index_entry TEXT,
    btu_segment TEXT,
    appetite_category TEXT,
    hazard_grade_gl TEXT,
    hazard_grade_umbrella TEXT,
    segment_notes TEXT,
    underwriting_notes TEXT,
    external_marketing_alignment TEXT,
    source_appetite_file TEXT,
    source_hazard_file TEXT
);

CREATE TABLE IF NOT EXISTS metadata (
    key TEXT PRIMARY KEY,
    value TEXT
);
