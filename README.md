# Ecological Data Ingestion Architecture

## Overview

This project demonstrates a modular ingestion pipeline designed for structured ecological observation data.

The system enforces:

- Reproducibility
- Formatting consistency
- Controlled validation
- Structured archival output

---

## Architectural Flow

FIELD SUBMISSION  
→ SCHEMA VALIDATION  
→ NORMALIZATION LAYER  
→ STRUCTURED ARCHIVE  

---

## Modules

- ingestion.py – CSV loading
- validation.py – Schema enforcement
- normalization.py – Field standardization
- main.py – Pipeline orchestration

---

## Execution

python3 main.py

---

## Design Philosophy

This is a layered ingestion system demonstrating separation of concerns.