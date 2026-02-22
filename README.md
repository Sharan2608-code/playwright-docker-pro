# Full-Spectrum SDET Framework (2026)

This repository demonstrates a modern, containerized QA Automation framework. It bridges the gap between **UI Automation**, **Database Integrity**, and **Infrastructure-as-Code**.

## 🚀 Core Capabilities
* **UI Testing:** Powered by Playwright (Python) for fast, reliable browser automation.
* **Data Validation:** Integrated SQL testing using SQLite to verify data persistence.
* **Containerization:** Fully Dockerized to ensure "It works on every machine."
* **CI/CD Ready:** Optimized for GitHub Actions and automated reporting.

## 🛠️ Technology Stack
* **Language:** Python 3.10+
* **Automation:** Playwright
* **Database:** SQL / SQLite
* **Infrastructure:** Docker
* **Test Runner:** Pytest

## 📦 How to Run

### 1. Using Docker (Recommended)
Build and run the entire suite without installing local dependencies:
```bash
docker build -t sdet-pro-lab .
docker run --rm sdet-pro-lab pytest -s