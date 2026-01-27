# Python ETL Pipeline (CSV-Based)

This project demonstrates a reusable **ETL (Extract, Transform, Load)** workflow implemented in Python.  
It is designed as a lightweight, modular example of how structured data can be ingested, cleaned, transformed, and prepared for downstream use.

The code is written with **clarity, reusability, and real-world patterns** in mind, making it suitable both for learning and as a foundation for production pipelines.

---

## Features

- Modular ETL design using reusable Python functions
- CSV data extraction with validation
- Data cleaning and transformation logic
- Basic error handling and logging-friendly structure
- Easily extensible to databases, APIs, or cloud storage

---

## Project Structure


- `etl.py` contains the full ETL workflow implemented as reusable functions:
  - Extraction
  - Transformation
  - Loading
  - Orchestration logic

---

## Example Workflow

1. **Extract**  
   Reads structured CSV data from disk.

2. **Transform**  
   - Cleans raw data  
   - Handles missing or malformed values  
   - Applies basic transformations and normalization  

3. **Load**  
   Outputs processed data in a clean, structured format suitable for:
   - Analytics
   - Reporting
   - Further processing

---

## Technologies Used

- Python
- Pandas
- CSV file handling

---

## Use Cases

- ETL pipeline prototyping
- Data preprocessing for analytics
- Automation of recurring data cleaning tasks
- Foundation for API- or database-backed pipelines

---

## Notes

This project focuses on **core ETL concepts and clean structure**, rather than external dependencies.  
It can be easily extended to:
- Read from APIs or databases
- Write to data warehouses
- Run as a scheduled or containerized job

---

## Author

Developed by **Bradley**
