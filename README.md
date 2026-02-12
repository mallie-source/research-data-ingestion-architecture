# Research Data Ingestion Architecture

A modular ingestion system designed to standardize, validate, and normalize ecological field research submissions across distributed contributors.

## Architecture Layers

1. **Ingestion**
   - Controlled intake of structured CSV data
   - No transformation at this stage

2. **Validation**
   - Schema enforcement
   - Required field checks
   - Date format validation
   - Numeric integrity checks

3. **Normalization**
   - Standardized casing
   - ISO date formatting
   - Structured output transformation

4. **Output Layer**
   - Clean structured dataset
   - Rejected record log

## Pipeline Flow

FIELD SUBMISSION  
↓  
SCHEMA VALIDATION  
↓  
NORMALIZATION LAYER  
↓  
STRUCTURED ARCHIVE  

## Design Principles

- Separation of concerns
- Deterministic processing
- Reproducibility
- Structured integrity
- Clear rejection handling

## How To Run

```bash
python3 main.py