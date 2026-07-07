"""
Loader script that reads the two Excel attachments and writes a SQLite DB at ./data/appetite.db
Usage:
  python loader_at.py --appetite "path/to/BTU NAICS Appetite Guide.xlsx" --hazard "path/to/BTU NAICS GL+Umbrella Hazard Grade Index.xlsx"
"""
import argparse
import os
import sqlite3
import pandas as pd
from at_db import DB_PATH


def normalize_code(c):
    if pd.isna(c):
        return None
    return str(c).strip()


def find_code_col(df):
    for candidate in ['NAICS','NAICS Code','naics_code','NAICS_Code','Code','NAICS Code 6']:
        if candidate in df.columns:
            return candidate
    # fallback
    return df.columns[0]


def load(appetite_path, hazard_path, out_db=DB_PATH):
    os.makedirs(os.path.dirname(out_db), exist_ok=True)
    ap_df = pd.read_excel(appetite_path, dtype=str)
    hz_df = pd.read_excel(hazard_path, dtype=str)

    ap_code = find_code_col(ap_df)
    hz_code = find_code_col(hz_df)
    ap_df = ap_df.rename(columns={ap_code: 'naics_code'})
    hz_df = hz_df.rename(columns={hz_code: 'naics_code'})

    ap_df['naics_code'] = ap_df['naics_code'].map(normalize_code)
    hz_df['naics_code'] = hz_df['naics_code'].map(normalize_code)

    ap_df['naics_title'] = ap_df.apply(lambda r: r.get('Title') or r.get('NAICS Title') or r.get('Description') or '', axis=1)
    ap_df['naics_description'] = ap_df.apply(lambda r: r.get('Overview') or r.get('Index Entry') or r.get('Description') or '', axis=1)
    ap_df['index_entry'] = ap_df.apply(lambda r: r.get('Index Entry') or r.get('Index') or '', axis=1)
    ap_df['btu_segment'] = ap_df.apply(lambda r: r.get('Segment') or r.get('BTU Segment') or '', axis=1)
    ap_df['appetite_category'] = ap_df.apply(lambda r: r.get('Appetite') or r.get('Appetite Category') or '', axis=1)
    ap_df['segment_notes'] = ap_df.apply(lambda r: r.get('Segment Notes') or r.get('Notes') or '', axis=1)
    ap_df['underwriting_notes'] = ap_df.apply(lambda r: r.get('Underwriting Notes') or '', axis=1)
    ap_df['external_marketing_alignment'] = ap_df.apply(lambda r: r.get('External Marketing Alignment') or '', axis=1)

    hz_df['hazard_grade_gl'] = hz_df.apply(lambda r: r.get('GL Hazard Grade') or r.get('Hazard Grade GL') or r.get('GL') or '', axis=1)
    hz_df['hazard_grade_umbrella'] = hz_df.apply(lambda r: r.get('Umbrella Hazard Grade') or r.get('Hazard Grade Umbrella') or r.get('Umbrella') or '', axis=1)

    merged = pd.merge(ap_df[['naics_code','naics_title','naics_description','index_entry','btu_segment','appetite_category','segment_notes','underwriting_notes','external_marketing_alignment']],
                      hz_df[['naics_code','hazard_grade_gl','hazard_grade_umbrella']],
                      on='naics_code', how='outer')
    merged = merged.fillna('')

    conn = sqlite3.connect(out_db)
    merged.to_sql('naics_records', conn, if_exists='replace', index=False)
    conn.close()

    # Build TF-IDF index
    from at_search import SearchIndex
    idx = SearchIndex()
    idx.build()
    print('Loaded', len(merged), 'records into', out_db)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--appetite', required=True)
    p.add_argument('--hazard', required=True)
    args = p.parse_args()
    load(args.appetite, args.hazard)
