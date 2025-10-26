-- Enable UUID generation
CREATE EXTENSION IF NOT EXISTS "pgcrypto";


CREATE TABLE IF NOT EXISTS document (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  source_path TEXT,
  file_name TEXT,
  mime_type VARCHAR(64),
  uploader_id VARCHAR(128),
  document_category VARCHAR(64),  -- 'outpatient', 'lab', 'imaging', 'medication'
  received_at TIMESTAMP DEFAULT now(),
  status VARCHAR(32) DEFAULT 'pending',
  notes TEXT
);


CREATE TABLE IF NOT EXISTS extracted_note (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid()
);
---------------------------------------------------------
-- A. INGESTION LAYER
---------------------------------------------------------

-- Raw uploaded document (e.g., scanned outpatient report, lab report)
CREATE TABLE IF NOT EXISTS ingestion_document (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  source_path TEXT,
  file_name TEXT,
  mime_type VARCHAR(64),
  ingest_method VARCHAR(64),  -- 'upload', 'batch', 'api'
  uploader_id VARCHAR(128),
  document_category VARCHAR(64),  -- 'outpatient', 'lab', 'imaging', 'medication'
  received_at TIMESTAMP DEFAULT now(),
  status VARCHAR(32) DEFAULT 'pending',
  notes TEXT
);

-- AI/ML pipeline processing details
CREATE TABLE IF NOT EXISTS ingestion_process (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  ingestion_document_id UUID REFERENCES ingestion_document(id),
  process_type VARCHAR(64), -- 'ocr', 'nlp', 'entity_extraction', 'fhir_mapping'
  model_name TEXT,
  model_version TEXT,
  parameters JSONB,
  started_at TIMESTAMP,
  completed_at TIMESTAMP,
  status VARCHAR(32) DEFAULT 'completed',
  log TEXT
);

-- OCR/NLP processed data output
CREATE TABLE IF NOT EXISTS ingestion_output (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  ingestion_process_id UUID REFERENCES ingestion_process(id),
  raw_text TEXT,
  structured_json JSONB,
  confidence_score NUMERIC(5,2),
  validated BOOLEAN DEFAULT FALSE,
  created_at TIMESTAMP DEFAULT now()
);

---------------------------------------------------------
-- B. CORE CLINICAL / ADMINISTRATIVE ENTITIES
---------------------------------------------------------

CREATE TABLE IF NOT EXISTS patient (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  fhir_id VARCHAR(128) UNIQUE,
  identifier TEXT,               -- MRN or other external ID
  name TEXT,
  gender VARCHAR(16),
  birth_date DATE,
  address JSONB,
  telecom JSONB,
  created_at TIMESTAMP DEFAULT now()
);

CREATE TABLE IF NOT EXISTS practitioner (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  fhir_id VARCHAR(128) UNIQUE,
  name TEXT,
  role TEXT,
  identifier TEXT,
  telecom JSONB,
  created_at TIMESTAMP DEFAULT now()
);

CREATE TABLE IF NOT EXISTS encounter (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  fhir_id VARCHAR(128) UNIQUE,
  patient_id UUID REFERENCES patient(id),
  practitioner_id UUID REFERENCES practitioner(id),
  encounter_datetime TIMESTAMP,
  encounter_type VARCHAR(64),
  reason TEXT,
  status VARCHAR(32) DEFAULT 'finished',
  created_at TIMESTAMP DEFAULT now()
);

---------------------------------------------------------
-- C. REPORT DOCUMENTS (payer-relevant)
---------------------------------------------------------

-- Outpatient Visit Report
CREATE TABLE IF NOT EXISTS ingestion_outpatient_report (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  encounter_id UUID REFERENCES encounter(id),
  patient_id UUID REFERENCES patient(id),
  ingestion_document_id UUID REFERENCES ingestion_document(id),
  chief_complaint TEXT,
  assessment TEXT,
  plan TEXT,
  follow_up TEXT,
  author_id UUID REFERENCES practitioner(id),
  report_datetime TIMESTAMP DEFAULT now(),
  provenance JSONB,
  fhir_path TEXT DEFAULT 'Composition',
  created_at TIMESTAMP DEFAULT now()
);

-- Laboratory Result Report
CREATE TABLE IF NOT EXISTS ingestion_laboratory_report (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  patient_id UUID REFERENCES patient(id),
  encounter_id UUID REFERENCES encounter(id),
  ingestion_document_id UUID REFERENCES ingestion_document(id),
  source_lab TEXT,
  accession_number VARCHAR(128),
  report_date TIMESTAMP WITH TIME ZONE,
  report_text TEXT,
  report_json JSONB,
  provenance JSONB,
  fhir_path TEXT DEFAULT 'DiagnosticReport',
  created_at TIMESTAMP WITH TIME ZONE DEFAULT now()
);

-- Imaging Report
CREATE TABLE IF NOT EXISTS ingestion_imaging_report (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  patient_id UUID REFERENCES patient(id),
  encounter_id UUID REFERENCES encounter(id),
  ingestion_document_id UUID REFERENCES ingestion_document(id),
  modality VARCHAR(32),
  study_datetime TIMESTAMP WITH TIME ZONE,
  finding_text TEXT,
  impression_text TEXT,
  dcm_reference TEXT,
  provenance JSONB,
  fhir_path TEXT DEFAULT 'DiagnosticReport',
  created_at TIMESTAMP WITH TIME ZONE DEFAULT now()
);

-- Medication Report
CREATE TABLE IF NOT EXISTS ingestion_medication_report (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  patient_id UUID REFERENCES patient(id),
  encounter_id UUID REFERENCES encounter(id),
  ingestion_document_id UUID REFERENCES ingestion_document(id),
  medication_name TEXT,
  dose TEXT,
  route TEXT,
  frequency TEXT,
  duration TEXT,
  prescribing_practitioner UUID REFERENCES practitioner(id),
  report_text TEXT,
  provenance JSONB,
  fhir_path TEXT DEFAULT 'MedicationStatement',
  created_at TIMESTAMP WITH TIME ZONE DEFAULT now()
);

---------------------------------------------------------
-- D. FHIR RESOURCE MAPPING AND PROVENANCE
---------------------------------------------------------

-- Stores an FHIR JSON copy of a resource for exchange or provenance
CREATE TABLE IF NOT EXISTS fhir_resource (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  resource_type VARCHAR(64) NOT NULL,
  resource_id VARCHAR(128), -- e.g. Observation/id
  source_table VARCHAR(64),
  source_record_id UUID,
  fhir_json JSONB,
  created_at TIMESTAMP DEFAULT now(),
  last_updated_at TIMESTAMP DEFAULT now()
);

-- Provenance / audit trail for FHIR and ingestion mappings
CREATE TABLE IF NOT EXISTS provenance_event (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  target_resource VARCHAR(64),  -- 'Patient', 'Observation', etc.
  target_id UUID,
  activity VARCHAR(128),        -- 'created', 'updated', 'validated'
  agent JSONB,
  recorded TIMESTAMP DEFAULT now(),
  details JSONB
);

-- Document / Attachment reference
CREATE TABLE IF NOT EXISTS ingestion_attachment (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  parent_resource VARCHAR(64),  -- 'DiagnosticReport', 'DocumentReference', etc.
  parent_id UUID,
  file_name TEXT,
  storage_uri TEXT,
  mime_type VARCHAR(64),
  size_bytes BIGINT,
  hash TEXT,
  created_at TIMESTAMP DEFAULT now()
);

---------------------------------------------------------
-- Laboratory & Diagnostic Extensions
---------------------------------------------------------

CREATE TABLE IF NOT EXISTS lab_order (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  order_id VARCHAR(128) NOT NULL,
  patient_id VARCHAR(128),
  encounter_id VARCHAR(128),
  requester_id VARCHAR(128),
  order_datetime TIMESTAMP WITH TIME ZONE,
  priority VARCHAR(32),
  status VARCHAR(32) DEFAULT 'active',
  order_payload JSONB,
  provenance JSONB,
  fhir_path VARCHAR(300),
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
  fhir_path VARCHAR(300),
  provenance JSONB,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT now()
);

CREATE TABLE IF NOT EXISTS lab_result (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  diagnostic_report_id UUID REFERENCES diagnostic_report(id),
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
  fhir_path VARCHAR(300),
  provenance JSONB,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT now()
);

CREATE TABLE IF NOT EXISTS imaging_report (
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
  fhir_path VARCHAR(300),
  provenance JSONB,
  created_at TIMESTAMP WITH TIME ZONE DEFAULT now()
);

CREATE TABLE IF NOT EXISTS procedure_order (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  order_id VARCHAR(128),
  patient_id VARCHAR(128),
  encounter_id VARCHAR(128),
  procedure_code VARCHAR(64),
  procedure_text TEXT,
  requested_datetime TIMESTAMP WITH TIME ZONE,
  status VARCHAR(32) DEFAULT 'requested',
  provenance JSONB,
  fhir_path VARCHAR(300),
  created_at TIMESTAMP WITH TIME ZONE DEFAULT now()
);

CREATE TABLE IF NOT EXISTS procedure_report (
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
    order_id VARCHAR(128),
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
    provenance JSON,
    fhir_path TEXT DEFAULT 'MedicationRequest',
    created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS allergy (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    patient_id VARCHAR(128),
    substance TEXT,
    reaction TEXT,
    severity VARCHAR(32),
    status VARCHAR(32) DEFAULT 'active',
    provenance JSON,
    fhir_path TEXT DEFAULT 'AllergyIntolerance',
    created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS report_attachment (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  related_report_type TEXT,
  related_report_id TEXT,
  filename TEXT,
  s3_path TEXT,
  mime_type VARCHAR(64),
  fhir_path TEXT DEFAULT 'DiagnosticReport',
  created_at TIMESTAMP WITH TIME ZONE DEFAULT now()
);


-- ========================================
-- Observation Table (FHIR: Observation)
-- ========================================
CREATE TABLE IF NOT EXISTS observation (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    patient_id UUID NOT NULL REFERENCES patient(id) ON DELETE CASCADE,
    encounter_id UUID REFERENCES encounter(id) ON DELETE SET NULL,
    status VARCHAR(32) NOT NULL,                  -- e.g. final, amended, registered
    category VARCHAR(64),                         -- e.g. vital-signs, laboratory
    code TEXT NOT NULL,                           -- LOINC or SNOMED code
    display TEXT,                                 -- Human-readable code text
    effective_datetime TIMESTAMP,                 -- When observation was made
    value_quantity DOUBLE PRECISION,              -- e.g. 120
    value_unit VARCHAR(32),                       -- e.g. mmHg, bpm
    interpretation VARCHAR(64),                   -- e.g. normal, high, low
    note TEXT,                                    -- clinician comments
    performer VARCHAR(128),                       -- clinician or system
    fhir_path TEXT DEFAULT 'Observation',         -- link to FHIR mapping
    created_at TIMESTAMP DEFAULT NOW()
);

-- ========================================
-- Condition Table (FHIR: Condition)
-- ========================================
CREATE TABLE IF NOT EXISTS condition (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    patient_id UUID NOT NULL REFERENCES patient(id) ON DELETE CASCADE,
    encounter_id UUID REFERENCES encounter(id) ON DELETE SET NULL,
    clinical_status VARCHAR(32),                  -- active, remission, resolved
    verification_status VARCHAR(32),              -- confirmed, unconfirmed
    category VARCHAR(64),                         -- e.g. problem-list-item
    code TEXT NOT NULL,                           -- SNOMED/ICD code
    display TEXT,                                 -- Human-readable label
    onset_date TIMESTAMP,                         -- when condition began
    abatement_date TIMESTAMP,                     -- when condition resolved
    severity VARCHAR(32),                         -- mild, moderate, severe
    recorded_by VARCHAR(128),
    note TEXT,
    fhir_path TEXT DEFAULT 'Condition',
    created_at TIMESTAMP DEFAULT NOW()
);

---------------------------------------------------------
-- E. INDEXES
---------------------------------------------------------
CREATE INDEX IF NOT EXISTS idx_patient_identifier ON patient(identifier);
CREATE INDEX IF NOT EXISTS idx_encounter_patient ON encounter(patient_id);
CREATE INDEX IF NOT EXISTS idx_labresult_patient_time ON lab_result (patient_id, specimen_datetime);
CREATE INDEX IF NOT EXISTS idx_labreport_patient_date ON laboratory_report (patient_id, report_date);
CREATE INDEX IF NOT EXISTS idx_outpatient_report_date ON outpatient_report (patient_id, report_datetime);
CREATE INDEX IF NOT EXISTS idx_ingestion_doc_status ON ingestion_document(status);
CREATE INDEX IF NOT EXISTS idx_ingestion_process_type ON ingestion_process(process_type);
CREATE INDEX IF NOT EXISTS idx_fhir_resource_type ON fhir_resource(resource_type);
CREATE INDEX IF NOT EXISTS idx_labresult_patient_time ON lab_result (patient_id, specimen_datetime);
CREATE INDEX IF NOT EXISTS idx_diagreport_patient_date ON diagnostic_report (patient_id, report_date);
CREATE INDEX IF NOT EXISTS idx_labresult_loinc ON lab_result (loinc_code);
CREATE INDEX IF NOT EXISTS idx_labresult_text_gin ON lab_result USING GIN (to_tsvector('english', coalesce(result_text,'')));

ALTER TABLE lab_result ADD COLUMN IF NOT EXISTS fhir_path TEXT DEFAULT 'Observation';
ALTER TABLE medication_order ADD COLUMN IF NOT EXISTS fhir_path TEXT DEFAULT 'MedicationRequest';
ALTER TABLE allergy ADD COLUMN IF NOT EXISTS fhir_path TEXT DEFAULT 'AllergyIntolerance';
ALTER TABLE diagnostic_report ADD COLUMN IF NOT EXISTS fhir_path TEXT DEFAULT 'DiagnosticReport';
ALTER TABLE procedure_order ADD COLUMN IF NOT EXISTS fhir_path TEXT DEFAULT 'ServiceRequest';
ALTER TABLE lab_order ADD COLUMN IF NOT EXISTS fhir_path TEXT DEFAULT 'ServiceRequest';
ALTER TABLE imagine_result ADD COLUMN IF NOT EXISTS fhir_path TEXT DEFAULT 'Observation';
ALTER TABLE procedure_result ADD COLUMN IF NOT EXISTS fhir_path TEXT DEFAULT 'Observation';