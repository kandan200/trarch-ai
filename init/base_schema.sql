-- Enable UUID generation
CREATE EXTENSION IF NOT EXISTS "pgcrypto";

---------------------------------------------------------
-- Core Tables (previously defined)
---------------------------------------------------------

CREATE TABLE IF NOT EXISTS patient (
  id VARCHAR(128) PRIMARY KEY,
  name TEXT,
  dob DATE,
  gender VARCHAR(16),
  created_at TIMESTAMP DEFAULT now()
);

CREATE TABLE IF NOT EXISTS encounter (
  id VARCHAR(128) PRIMARY KEY,
  patient_id VARCHAR(128) REFERENCES patient(id),
  encounter_date TIMESTAMP,
  encounter_type VARCHAR(64),
  reason TEXT,
  created_at TIMESTAMP DEFAULT now()
);

CREATE TABLE IF NOT EXISTS document (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  patient_id VARCHAR(128) REFERENCES patient(id),
  encounter_id VARCHAR(128) REFERENCES encounter(id),
  doc_type VARCHAR(64),
  source_path TEXT,
  ocr_text TEXT,
  upload_datetime TIMESTAMP DEFAULT now()
);

CREATE TABLE IF NOT EXISTS extracted_note (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  document_id UUID REFERENCES document(id),
  encounter_id VARCHAR(128),
  patient_id VARCHAR(128),
  section TEXT,
  extracted_json JSONB,
  model_version TEXT,
  created_at TIMESTAMP DEFAULT now()
);

---------------------------------------------------------
-- Laboratory & Diagnostic Extensions
---------------------------------------------------------

CREATE TABLE IF NOT EXISTS lab_order (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  order_id VARCHAR(128) UNIQUE NOT NULL,
  patient_id VARCHAR(128),
  encounter_id VARCHAR(128),
  requester_id VARCHAR(128),
  order_datetime TIMESTAMP WITH TIME ZONE,
  priority VARCHAR(32),
  status VARCHAR(32) DEFAULT 'active',
  order_payload JSONB,
  provenance JSONB,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT now()
);

CREATE TABLE IF NOT EXISTS diagnostic_report (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  report_id VARCHAR(128) UNIQUE NOT NULL,
  patient_id VARCHAR(128),
  encounter_id VARCHAR(128),
  source_lab VARCHAR(256),
  accession_number VARCHAR(128),
  report_date TIMESTAMP WITH TIME ZONE,
  report_text TEXT,
  report_json JSONB,
  document_id UUID REFERENCES document(id),
  provenance JSONB,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT now()
);

CREATE TABLE IF NOT EXISTS lab_result (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  diagnostic_report_id UUID REFERENCES diagnostic_report(id),
  extracted_note_id UUID REFERENCES extracted_note(id),
  patient_id VARCHAR(128),
  encounter_id VARCHAR(128),
  test_name TEXT,
  loinc_code VARCHAR(32),
  result_value DOUBLE PRECISION,
  result_text TEXT,
  unit VARCHAR(64),
  reference_range TEXT,
  abnormal_flag VARCHAR(16),
  specimen_datetime TIMESTAMP WITH TIME ZONE,
  result_status VARCHAR(32) DEFAULT 'final',
  provenance JSONB,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT now()
);

CREATE TABLE IF NOT EXISTS imaging_result (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  report_id UUID REFERENCES diagnostic_report(id),
  extracted_note_id UUID REFERENCES extracted_note(id),
  patient_id VARCHAR(128),
  encounter_id VARCHAR(128),
  modality VARCHAR(32),
  study_datetime TIMESTAMP WITH TIME ZONE,
  finding_text TEXT,
  impression_text TEXT,
  dcm_reference TEXT,
  provenance JSONB,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT now()
);

CREATE TABLE IF NOT EXISTS procedure_order (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  order_id VARCHAR(128) UNIQUE,
  patient_id VARCHAR(128),
  encounter_id VARCHAR(128),
  procedure_code VARCHAR(64),
  procedure_text TEXT,
  requested_datetime TIMESTAMP WITH TIME ZONE,
  status VARCHAR(32) DEFAULT 'requested',
  provenance JSONB,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT now()
);

CREATE TABLE IF NOT EXISTS procedure_result (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  procedure_order_id UUID REFERENCES procedure_order(id),
  performed_datetime TIMESTAMP WITH TIME ZONE,
  outcome_text TEXT,
  outcome_code VARCHAR(64),
  provenance JSONB,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT now()
);

CREATE TABLE IF NOT EXISTS medication_order (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  order_id VARCHAR(128) UNIQUE,
  extracted_note_id UUID REFERENCES extracted_note(id),
  patient_id VARCHAR(128),
  encounter_id VARCHAR(128),
  medication_name TEXT,
  dose TEXT,
  route TEXT,
  frequency TEXT,
  start_date DATE,
  end_date DATE,
  status VARCHAR(32) DEFAULT 'active',
  ndc_code VARCHAR(32),
  provenance JSONB,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT now()
);

CREATE TABLE IF NOT EXISTS allergy (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  extracted_note_id UUID REFERENCES extracted_note(id),
  patient_id VARCHAR(128),
  substance TEXT,
  reaction TEXT,
  severity VARCHAR(32),
  status VARCHAR(32) DEFAULT 'active',
  provenance JSONB,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT now()
);

CREATE TABLE IF NOT EXISTS attachment (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  document_id UUID REFERENCES document(id),
  related_report_id UUID,
  filename TEXT,
  s3_path TEXT,
  mime_type VARCHAR(64),
  size_bytes BIGINT,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT now()
);

---------------------------------------------------------
-- Helpful Indexes
---------------------------------------------------------
CREATE INDEX IF NOT EXISTS idx_labresult_patient_time ON lab_result (patient_id, specimen_datetime);
CREATE INDEX IF NOT EXISTS idx_diagreport_patient_date ON diagnostic_report (patient_id, report_date);
CREATE INDEX IF NOT EXISTS idx_labresult_loinc ON lab_result (loinc_code);
CREATE INDEX IF NOT EXISTS idx_labresult_text_gin ON lab_result USING GIN (to_tsvector('english', coalesce(result_text,'')));