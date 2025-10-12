import json
import psycopg2
from datetime import datetime
from uuid import uuid4

# Example file path
INPUT_JSON = "sample_data/sample_lab_report.json"

def connect_db():
    return psycopg2.connect(
        dbname="medical_ai",
        user="postgres",
        password="postgres",
        host="localhost",
        port=5432
    )

def insert_diagnostic_report(conn, report):
    with conn.cursor() as cur:
        report_id = str(uuid4())
        cur.execute("""
            INSERT INTO diagnostic_report (
                id, report_id, patient_id, encounter_id, source_lab,
                accession_number, report_date, report_json, provenance
            ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            report_id,
            report.get("lab_report", {}).get("accession_number"),
            report.get("patient_id"),
            report.get("encounter_id"),
            report.get("lab_report", {}).get("source_lab"),
            report.get("lab_report", {}).get("accession_number"),
            report.get("lab_report", {}).get("report_date"),
            json.dumps(report.get("lab_report")),
            json.dumps({"ingest_time": datetime.utcnow().isoformat()})
        ))
        conn.commit()
        return report_id

def insert_lab_results(conn, report_id, report):
    with conn.cursor() as cur:
        for test in report["lab_report"]["tests"]:
            cur.execute("""
                INSERT INTO lab_result (
                    id, diagnostic_report_id, patient_id, encounter_id,
                    test_name, loinc_code, result_value, result_text, unit,
                    reference_range, abnormal_flag, specimen_datetime,
                    provenance
                ) VALUES (
                    gen_random_uuid(), %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s
                )
            """, (
                report_id,
                report["patient_id"],
                report["encounter_id"],
                test.get("test_name"),
                test.get("loinc_code"),
                test.get("value"),
                str(test.get("value")),
                test.get("unit"),
                test.get("reference_range"),
                test.get("abnormal_flag"),
                test.get("specimen_datetime"),
                json.dumps(test.get("provenance", {}))
            ))
        conn.commit()

def main():
    with open(INPUT_JSON, "r") as f:
        report = json.load(f)

    conn = connect_db()
    report_id = insert_diagnostic_report(conn, report)
    insert_lab_results(conn, report_id, report)
    conn.close()
    print(f"Inserted Diagnostic Report {report_id} and {len(report['lab_report']['tests'])} results")

if __name__ == "__main__":
    main()