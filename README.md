# 🌍 EcoScale: Expanding Production in the Face of Environmental Responsibility

**10Alytics Global Hackathon 2026 | SDG 12: Responsible Consumption & Production**

## 📌 Overview
Rapid industrial and economic growth in developing economies often outpaces public environmental awareness and waste-handling infrastructure. **EcoScale** is an interactive data intelligence and policy simulation web app that proves how educational quality and public eco-literacy serve as the essential guardrail for sustainable production.

## 🔍 Key Analytical Findings
* **The Unchecked Expansion Trap:** Countries experiencing rapid production growth alongside low learning-adjusted schooling suffer dramatically higher rates of inadequately managed plastic waste (`81.0%` in Nigeria) and severe urban flood exposure.
* **Education as a Disaster Guardrail:** Higher Learning-Adjusted Years of Schooling (`LAYS`) and female secondary enrolment strongly correlate with lower mismanaged waste and reduced PM2.5 air pollution (`p < 0.05`).
* **Actionable SDG 12 Simulation:** Combining community eco-literacy campaigns, school sustainability curricula, and Extended Producer Responsibility (EPR) policies can divert hundreds of thousands of tonnes of mismanaged plastic annually and reduce drainage-blocked urban flooding.

## 📂 Repository Structure
* `app.py` - Interactive Streamlit dashboard featuring global choropleth maps, quadrant comparisons, empirical scatter plots, and an SDG 12 intervention simulator.
* `sdg 12 equal literacy new.csv` - Cleaned, imputed, and merged master dataset combining official hackathon education indicators with global CO2, air quality, plastic waste, and flood disaster records (2010-present).
* `hackathon_analysis.ipynb` - Full Python pipeline covering data cleaning, country-level interpolation, deduplication, statistical hypothesis testing, and OLS regression.
* `requirements.txt` - Python dependencies for Streamlit Community Cloud deployment.

## 🚀 How to Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
```
