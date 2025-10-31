# GoldieGroup Materials Flow System (Dummy Repo)
This repository contains dummy data, dashboards, and templates illustrating cross-functional communication between **Procurement**, **Production**, **Logistics**, **Managers**, and **Directors** for Goldie Group electronics (phones, smartwatches, smart home devices, fitness trackers).

**What's included**
- `data/` — dummy CSV and Excel data: inventory, production schedule, logistics status, risk register.
- `dashboards/` — Jupyter notebooks with example Gantt chart and inventory visuals.
- `excel_tools/ERP_Workflow_Template.xlsx` — Excel template for manager & director approvals (purchase order workflow).
- `src/app.py` — Streamlit app to visualize inventory, risks, and schedule.
- `requirements.txt` — Python dependencies.

**How to run locally**
1. Install dependencies (preferably in a venv):
```bash
pip install -r requirements.txt
```
2. Run the Streamlit app:
```bash
streamlit run src/app.py
```
3. Open the notebooks in `dashboards/` for offline visual exploration.

---
This repo is sample/demo data and code intended for demonstration and quick prototyping.
