# Market Gap Analysis Bot: Local Restaurant Insights

A data analytics tool that automates the collection and processing of hyper-local restaurant data to identify underserved cuisine markets and business opportunities.

---

## 📌 Project Overview
When launching a new culinary venture, understanding local competitor density and customer satisfaction is critical. This project focuses on **College Road (Nashik)** as a case study, extracting and analyzing live competitor metrics (ratings, review counts, and cuisine types) directly from mapping platforms to locate market inefficiencies.

Rather than relying on tedious manual data entry, this project implements a programmatic workflow to intercept network data chunks and structure them instantly for analysis.

---

## 🛠️ Tech Stack
* **Language:** Python
* **Data Libraries:** Pandas, OpenPyxl
* **Environment:** Jupyter Notebook
* **Inspection Tools:** Browser Developer Tools (Network Subsystem)

---

## 🚀 Workflow & Implementation

### 1. Data Interception (Bypassing Bottlenecks)
Modern web platforms use dynamic lazy-loading, which restricts standard data visibility to a few visible items at a time. 
* Opened Browser DevTools to track active HTTP requests under the **Network** tab.
* Intercepted the raw data payloads (`search` query responses) triggered during live scrolling.
* Isolated the underlying JSON structure containing names, aggregate ratings, user review counts, and operational cuisines.

### 2. Data Pipeline & Standardization
Using **Jupyter Notebook**, a Python script parsed the raw data arrays and converted them into a clean tabular data structure.
* **Normalization:** Loaded unstructured arrays into a unified `Pandas` DataFrame.
* **Data Cleaning:** Handled missing features, removed tracking telemetry duplicates, and normalized string types (e.g., matching inconsistent cuisine tags).
* **Exporting:** Used `openpyxl` to seamlessly dump the structured data into an analytical spreadsheet format (`college_road_restaurants.xlsx`).

---

## 📊 Key Analytical Insights
Based on the processed dataset of 17 key commercial hubs on College Road, the following descriptive insights were uncovered:

* **High Market Saturation:** The region features an incredibly high density of South Indian dining establishments (*Anna Idli*, *Curry Leaves Bhavan*) and global continental bistros. These businesses maintain high average ratings ($>4.2\text{ stars}$) despite immense review counts, proving a steady, highly competitive local demand.
* **The Identified Market Gap:** While Italian and South Indian spaces consistently perform well, regional **North Indian** establishments (*Hakka Tikka*, *Palm Shells*) show lower consumer satisfaction trends, averaging below $4.0\text{ stars}$. 

💡 **Strategic Recommendation:** There is a clear market opportunity to launch a premium, quality-focused **North Indian Cloud Kitchen** targeting the College Road demographic to capture the demand left unaddressed by lower-performing competitors.

---

## 📂 Repository Structure
```text
Market-Gap-Analysis-Bot/
├── data/
│   └── college_road_restaurants.xlsx    # Final structured dataset
├── notebooks/
│   └── market_gap_analysis.ipynb        # Core Jupyter Notebook automation script
├── script.py                           # Standalone Python script version
├── requirements.txt                    # Python dependencies
└── README.md                           # Documentation
```

---

## ⚙️ Getting Started

### Installation
Clone this repository and install the dependencies:
```bash
pip install -r requirements.txt
```

### Running the Script
To run the automated ETL script and generate/refresh the dataset in the `data/` folder:
```bash
python script.py
```
