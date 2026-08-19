# IKS Water Conservation Recommendation System

## Project objective
A college-level Indian Knowledge Systems (IKS) project that uses environmental conditions and an explainable domain layer to recommend a traditional Indian water-management technique.

## Important dataset note
The supplied dataset contains a `Recommended_System` column, but exploratory analysis showed that it is almost evenly distributed across the eight classes and is weakly related to the environmental variables. A direct ML model trained on that field gives very low predictive performance.

To avoid presenting a misleading "high-accuracy" result, this project uses transparent, domain-informed IKS rules to create `Domain_Recommended_System` labels and trains a Random Forest model to learn those labels. The original field remains in the dataset for reference.

## Systems included
- Johad
- Khadin
- Kund
- Stepwell
- Baoli
- Ahar-Pyne
- Bamboo Drip
- Surangam

## Setup

Open a terminal in the project root:

```bash
pip install -r requirements.txt
python notebooks/analysis.py
python notebooks/train_model.py
streamlit run app/app.py
```

## Folder structure

```text
IKS-Water-Conservation-Project/
├── app/
│   ├── app.py
│   └── recommendation_engine.py
├── data/
│   └── IKS_Water_Conservation_Dataset.xlsx
├── models/
├── notebooks/
│   ├── analysis.py
│   └── train_model.py
├── report/
└── requirements.txt
```

## Viva point
The project is not claiming that ML has discovered historical truth. It is a decision-support prototype that combines modern ML with documented IKS-inspired rules.
