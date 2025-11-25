# U.S. Federal Oil & Gas Production Analysis: 2015-2025
## Comprehensive Time Series Forecasting, Price Elasticity, and Strategic Scenario Modeling

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow.svg)](https://powerbi.microsoft.com/)
[![Status](https://img.shields.io/badge/Status-Complete-success.svg)]()

---

## 📋 Table of Contents
- [Executive Summary](#executive-summary)
- [Business Context](#business-context)
- [Project Objectives](#project-objectives)
- [Dataset Overview](#dataset-overview)
- [Methodology & Technical Stack](#methodology--technical-stack)
- [Key Findings & Results](#key-findings--results)
- [Advanced Analytics](#advanced-analytics)
- [Business Impact & Recommendations](#business-impact--recommendations)
- [Visualizations & Dashboards](#visualizations--dashboards)
- [Project Structure](#project-structure)
- [How to Run](#how-to-run)
- [Technologies Used](#technologies-used)
- [Author & Contact](#author--contact)

---

## 🎯 Executive Summary

This comprehensive analysis examines **10+ years of U.S. federal oil and gas production data** (2015-2025), encompassing **470,830 production records** worth **$784.9 billion** in total production value. The project employs advanced time series forecasting, econometric modeling, and machine learning techniques to provide actionable insights for strategic planning in the oilfield services sector.

### **Project Scope**
- **Temporal Coverage:** January 2015 – May 2025 (125 months)
- **Geographic Scope:** All U.S. federal lands (onshore) and waters (offshore: Gulf of Mexico, Alaska, Pacific)
- **Data Volume:** 73,320 sales records analyzed, 17 visualizations generated, 4 predictive models developed

---

### **Key Performance Indicators**

| Metric | Value | Significance |
|--------|-------|--------------|
| **Total Oil Production** | 11.23 Billion barrels | 59% offshore (Gulf of Mexico dominant) |
| **Total Gas Production** | 18.90 Billion Mcf | 85% onshore (New Mexico/Colorado lead) |
| **Total Production Value** | $784.9 Billion | $725B oil (92%), $59B gas (8%) |
| **Historical CAGR (2015-2024)** | Oil: +5.95%, Gas: +4.65% | Strong post-COVID recovery |
| **2025 Forecast Growth** | Oil: +3.7%, Gas: +3.4% | Continued expansion expected |

[![**[INSERT: Production Trends Chart]**](visualizations/01_production_trends.png)](https://drive.google.com/file/d/1Q30i6ec7sG3zPIZ19ipzbNMQTgImVNLL/view?usp=sharing)

---

### **Strategic Findings Summary**

#### **1. Production Trends**
- **Post-COVID Surge:** Production increased 51% (gas) and 42% (oil) from 2020-2021 levels to 2022-2025 average
- **Regional Concentration:** 
  - New Mexico: 706% growth since 2015 (Permian Basin expansion)
  - Gulf of Mexico: -26% decline (mature offshore fields)
- **Seasonality:** 12.4% variance (December peak, February trough)

#### **2. Price Elasticity** (Econometric Regression Results)

| Commodity | Elasticity | 95% CI | P-Value | Interpretation |
|-----------|-----------|--------|---------|----------------|
| **Oil** | 0.089 | [-0.017, 0.195] | 0.102 | Highly Inelastic |
| **Gas** | 0.037 | [-0.102, 0.177] | 0.600 | Highly Inelastic |

**Business Implication:** A 10% price increase yields only 0.9% (oil) and 0.4% (gas) production response. **Federal production is supply-constrained**, not demand-driven, due to:
- Long-term lease commitments
- High sunk capital costs (especially offshore)
- Regulatory constraints
- Multi-year planning cycles

![Elasticity Analysis Chart](visualizations/17_price_elasticity_analysis.png)


#### **3. Forecasting Accuracy** (2025-2026 Projections)

| Model | Commodity | Test MAPE | 2025 Forecast | 2026 Forecast |
|-------|-----------|-----------|---------------|---------------|
| **SARIMA** | Oil | 3.20% | 1.42B bbl | 1.49B bbl |
| **Prophet** | Oil | 4.16% | 1.44B bbl | 1.51B bbl |
| **SARIMA** | Gas | 7.63% | 2.61B Mcf | 2.73B Mcf |
| **Prophet** | Gas | 6.78% | 2.73B Mcf | 2.92B Mcf |

**Model Performance:** All forecasts achieve <10% MAPE, meeting industry-acceptable accuracy standards for operational planning.

![Forecast Comparison Chart](data_analysis/forecasting/future_forecast_2025_2026.png)


#### **4. Scenario Analysis** (Strategic Risk Assessment)

| Scenario | Oil Impact | Gas Impact | Service Demand Index | Probability |
|----------|-----------|------------|---------------------|-------------|
| **Baseline (2025)** | 1.42B bbl | 2.61B Mcf | 100 | Current trajectory |
| **Oil Crash ($40/bbl)** | -4.3% (-60M bbl) | -1.3% | 97 ↓ | Medium (15-20%) |
| **Oil Surge ($100/bbl)** | +2.7% (+39M bbl) | +0.8% | 102 ↑ | Low-Med (10-15%) |
| **Offshore Decline (30%)** | **-14.5%** (-206M bbl) | -1.6% | **83 ↓↓** | **High (30-40%)** |

**Critical Insight:** Energy transition scenario (30% offshore decline) poses the **greatest strategic risk**, causing a 17% reduction in oilfield service demand due to Gulf of Mexico concentration.

![Scenario Comparison Chart](data_analysis/scenarios/scenario_comparison.png)

#### **5. Market Segmentation** (Regional Clustering)

Three distinct market clusters identified via K-means clustering (Silhouette Score: 0.384):

| Cluster | States/Regions | Production Share | Growth | Volatility | Strategic Priority |
|---------|---------------|------------------|--------|------------|-------------------|
| **0: Major Growth Stable** | AK, CA, ND, UT, WY | 15.9% | 5.8% YoY | Low (2.50) | High Priority |
| **1: Major Growth Stable** | **NM, Offshore (Gulf)** | **68.7%** | 5.6% YoY | Low (2.67) | **CROWN JEWEL** |
| **2: Major Growth Volatile** | CO, LA, TX | 15.4% | 5.3% YoY | High (4.60) | Risk-Managed Priority |

**Strategic Recommendation:** Allocate 70% of service capacity to Cluster 1 (NM + Gulf), 20% to Cluster 0, and 10% to Cluster 2.

![Clustering Visualization](data_analysis/clustering/regional_clustering_analysis.png)

#### **6. Data Quality & Anomalies**

- **Z-Score Anomalies Detected:** 4 (all price-related, no volume outliers)
- **ML-Detected Anomalies:** 10 (5.6% of dataset via Isolation Forest)
- **Significant Production Events:** 8 (5 spikes, 3 drops)
- **Critical Anomalies:** 1 (Aug 2022 gas price spike, Z=4.29)

**Assessment:** Data quality is excellent with 99%+ valid records. Most anomalies are real market events (COVID-19 impact, recovery), not data errors.

![Anomaly Detection Chart](data_analysis/anomalies/anomaly_detection_analysis.png)

---

## 🏢 Business Context

The U.S. federal government manages oil and gas production across **20+ states** and **three offshore regions**, generating substantial revenue for federal and Native American communities. Understanding production dynamics is critical for:

- **Oilfield Service Companies:** Demand forecasting, capacity planning, resource allocation
- **Policy Makers:** Revenue projections, environmental regulation impact assessment
- **Energy Analysts:** Market trend analysis, supply-demand modeling
- **Investment Firms:** Portfolio risk assessment, sector exposure optimization

This analysis specifically addresses strategic planning needs for **oilfield services companies** (drilling, subsea, completion services) operating in federal jurisdictions.

---

## 🎯 Project Objectives

### **Primary Objectives**
1. **Forecast Production:** Develop reliable 24-month forecasts for oil and gas production using advanced time series models
2. **Quantify Price Sensitivity:** Estimate price elasticity to understand production response to market volatility
3. **Scenario Modeling:** Assess production impact under price shocks and energy transition scenarios
4. **Market Segmentation:** Identify regional clusters for targeted service strategies

### **Secondary Objectives**
5. **Data Quality Validation:** Detect anomalies and ensure analytical reliability
6. **Trend Analysis:** Identify temporal, seasonal, and geographic patterns
7. **Business Intelligence:** Translate findings into actionable strategic recommendations

---


## 📊 Dataset Overview

### **Source**
- **Publisher:** U.S. Department of the Interior – Office of Natural Resources Revenue (ONRR)
- **Original Dataset:** OGOR-B Monthly Production Disposition Reports
- **License:** Creative Commons CC0 (Public Domain)
- **Kaggle Dataset:** [U.S. Oil and Gas Production 2015-2025](https://www.kaggle.com/datasets/pinuto/us-oil-and-gas-production-and-disposition-20152025)

### **Data Characteristics**

| Attribute | Description |
|-----------|-------------|
| **Records** | 470,830 production transactions |
| **Temporal Span** | January 2015 – May 2025 (125 months) |
| **Geographic Coverage** | Federal lands (onshore), Federal waters (offshore: Gulf, Alaska, Pacific), Native American lands |
| **Commodities** | Oil (barrels), Natural Gas (thousand cubic feet) |
| **Key Variables** | Production Date, Volume, Commodity, State, Land Category, Disposition Code, Price (merged from FRED) |

### **Data Processing**
- **Missing Values:** 3.5% geographic data (filled with "Offshore" for offshore records)
- **Volume Conversion:** String format with commas converted to numeric (470,830 records processed)
- **Price Integration:** WTI Crude Oil and Henry Hub Natural Gas prices merged via FRED API
- **Feature Engineering:** 23 features created (temporal, lagged prices, rolling averages, growth rates)

---

## 🛠️ Methodology & Technical Stack

### **Analysis Workflow**
```
Phase 1: Data Preparation → Phase 2: Exploratory Analysis → Phase 3: Advanced Analytics → Phase 4: Visualization → Phase 5: Reporting
```

### **Phase 1: Data Preparation**
- **Tools:** Python (Pandas, NumPy)
- **Tasks:**
  - Data loading and integration (production + price data)
  - Missing value imputation (geographic fields)
  - Data type conversion (volume strings to numeric)
  - Feature engineering (23 features: temporal, lagged prices, moving averages)
  - Quality assurance (duplicate detection, outlier flagging)

### **Phase 2: Exploratory Data Analysis (EDA)**
- **Tools:** Python (Matplotlib, Seaborn), Statistical packages
- **Analyses:**
  - Production trends (2015-2025 time series)
  - Seasonality decomposition (trend, seasonal, residual)
  - Geographic distribution (state rankings, onshore/offshore split)
  - Price-production correlation (contemporaneous and lagged)
  - Disposition patterns (measurement quality, flaring rates)
- **Outputs:** 17 publication-quality visualizations

### **Phase 3: Advanced Analytics**

#### **3.1 Time Series Forecasting**
- **Models:** SARIMA(1,1,1)(1,1,1,12), Prophet
- **Validation:** Walk-forward validation (train: 2015-2022, test: 2023-2024)
- **Metrics:** MAPE, RMSE, MAE
- **Tools:** Statsmodels, Facebook Prophet
- **Results:** 
  - Oil SARIMA MAPE: 3.20% (excellent)
  - Gas Prophet MAPE: 6.78% (very good)

#### **3.2 Price Elasticity Analysis**
- **Method:** Econometric regression (log-log specification)
- **Model:** `log(Production) ~ log(Price_Lag_6M) + Land_Category + Time_Trend`
- **Tools:** Statsmodels OLS, SciPy
- **Diagnostics:** Durbin-Watson (autocorrelation), Breusch-Pagan (heteroskedasticity)
- **Results:** 
  - Oil elasticity: 0.089 (p=0.102, not significant)
  - Gas elasticity: 0.037 (p=0.600, not significant)

#### **3.3 Scenario Modeling**
- **Scenarios:** Price crash ($40), price surge ($100), offshore decline (30%)
- **Method:** Elasticity-based projections with sensitivity analysis
- **Tools:** Python (Pandas, NumPy)
- **Outputs:** Production forecasts and service demand indices per scenario

#### **3.4 Regional Clustering**
- **Method:** K-means clustering with PCA visualization
- **Features:** Total volume, volatility, growth rate, production value
- **Optimization:** Elbow method + Silhouette score
- **Tools:** Scikit-learn
- **Results:** 3 optimal clusters (Silhouette: 0.384)

#### **3.5 Anomaly Detection**
- **Methods:** 
  - Statistical: Z-score (threshold: |Z| > 3)
  - Machine Learning: Isolation Forest (contamination: 5%)
- **Tools:** SciPy, Scikit-learn
- **Validation:** Manual review of flagged anomalies

### **Phase 4: Power BI Dashboard**
- **Platform:** Microsoft Power BI Desktop
- **Features:**
  - 6-page interactive dashboard
  - 10+ data sources integrated
  - 15+ DAX measures for dynamic calculations
  - Cross-filtering and drill-through capabilities
- **Pages:** Executive Overview, Production Deep Dive, Price Dynamics, Geographic Analysis, Forecasts & Scenarios, Market Segmentation

### **Phase 5: Reporting & Documentation**
- **Deliverables:**
  - Technical report (comprehensive methodology)
  - Executive summary (2-page insights)
  - PowerPoint presentation (15 slides)
  - GitHub repository with full code

---

## 📈 Key Findings & Results

### **Finding 1: Strong Post-COVID Recovery**

Federal production rebounded significantly after the 2020 pandemic:

| Period | Oil Avg (bbl/month) | Gas Avg (Mcf/month) | Change from Pre-COVID |
|--------|---------------------|---------------------|----------------------|
| **2015-2019 (Pre-COVID)** | 76.8M | 128.9M | Baseline |
| **2020-2021 (COVID Era)** | 90.2M | 131.8M | +17% oil, +2% gas |
| **2022-2025 (Recovery)** | 108.7M | 195.2M | **+42% oil, +51% gas** |

**Interpretation:** Federal lands experienced accelerated development post-pandemic, driven by:
- Permian Basin expansion (New Mexico)
- High commodity prices (2022-2023)
- Technology improvements (horizontal drilling, fracking efficiency)

---

### **Finding 2: Price Inelasticity Dominates Federal Production**

Econometric analysis reveals federal production is **highly price-inelastic**:

**Oil Production Response:**
- Elasticity: 0.089 (95% CI: -0.017 to 0.195)
- **Practical Impact:** 10% price increase → 0.9% production increase
- **Statistical Significance:** Not significant (p=0.102)

**Gas Production Response:**
- Elasticity: 0.037 (95% CI: -0.102 to 0.177)
- **Practical Impact:** 10% price increase → 0.4% production increase
- **Statistical Significance:** Not significant (p=0.600)

**Regional Variation:**
- **Onshore Oil:** 0.129 elasticity (p<0.001, **significant**) ← Most price-responsive
- **Offshore Oil:** 0.057 elasticity (p=0.154, not significant) ← Least responsive
- **All Gas:** <0.04 elasticity (consistently insignificant) ← Extremely inelastic

**Why This Matters:**
- Federal production decisions are driven by long-term planning (5-10 year horizons)
- High sunk costs (especially offshore platforms) prevent rapid shut-ins
- Lease terms and regulatory requirements reduce flexibility
- **Service Demand Implication:** Oilfield services demand is stable and predictable, not volatile like commodity prices

---

### **Finding 3: Geographic Concentration Creates Strategic Vulnerability**

**Production Dominance:**
- **Top 2 Producers:** New Mexico (31.5%) + Gulf of Mexico (31.4%) = **62.9% of all federal production**
- **Top 5 Producers:** Account for 87% of total federal production

**Offshore Dependency:**
- **Oil:** 59% offshore (Gulf of Mexico = 96% of offshore oil)
- **Gas:** 15% offshore (predominantly onshore: NM, CO, WY)

**Growth Divergence:**
| Region | 2015 Production | 2024 Production | Growth |
|--------|----------------|----------------|--------|
| **New Mexico** | 258M units | 2,079M units | **+706%** |
| **Gulf of Mexico** | 1,068M units | 792M units | **-26%** |

**Strategic Risk:** Energy transition policies targeting offshore production would disproportionately impact federal output due to Gulf concentration.

---

### **Finding 4: Forecast Models Show Continued Modest Growth**

**2025-2026 Production Forecasts (SARIMA Model):**

| Year | Oil Forecast | vs 2024 | Gas Forecast | vs 2024 |
|------|--------------|---------|--------------|---------|
| **2025** | 1.42B bbl | +3.7% | 2.61B Mcf | +3.4% |
| **2026** | 1.49B bbl | +4.5% | 2.73B Mcf | +4.8% |

**Model Reliability:**
- **Oil SARIMA:** 3.20% MAPE on 2023-2024 test set (excellent accuracy)
- **Gas Prophet:** 6.78% MAPE on 2023-2024 test set (very good accuracy)
- Both models capture seasonality and trend effectively

**Business Implication:** Oilfield services should plan for **moderate capacity expansion** (3-5% annually) rather than aggressive scaling.

---

### **Finding 5: Scenario Analysis Reveals Offshore Decline as Primary Threat**

**Scenario Impact Summary:**

| Scenario | Likelihood | Oil Impact | Service Demand | Strategic Response |
|----------|-----------|-----------|----------------|-------------------|
| **Baseline** | Current trajectory | 1.42B bbl | 100 (index) | Maintain current strategy |
| **Price Crash ($40)** | 15-20% chance | -4.3% | 97 ↓ | Shift to efficiency services |
| **Price Surge ($100)** | 10-15% chance | +2.7% | 102 ↑ | Maximize onshore capacity |
| **Offshore Decline (30%)** | **30-40% chance** | **-14.5%** | **83 ↓↓** | **Portfolio diversification CRITICAL** |

**Critical Insight:** A 30% reduction in offshore production (realistic under aggressive energy transition policies) causes:
- 14.5% total oil production decline
- 17% reduction in oilfield service demand
- Disproportionate impact on subsea/offshore service lines
- **Recommendation:** Diversify into onshore services, digital solutions, and renewable energy support

---

## 🚀 Advanced Analytics

### **Time Series Decomposition**

![INSERT: Decomposition Chart](data_analysis/forecasting/diagnostics/time_series_decomposition.png)

**Observations:**
- **Trend:** Upward trajectory for both oil and gas (2015-2025)
- **Seasonality:** 12.4% variance (December peak due to year-end push, February trough due to fewer days and winter freeze-offs)
- **Residuals:** Normally distributed with acceptable variance

---

### **Elasticity Regression Diagnostics**

**Model Specification:**
```
log(Production_t) = α + β₁·log(Price_t-6) + β₂·Land_Category + β₃·Time_Trend + ε_t
```

**Diagnostic Results:**

| Test | Oil Model | Gas Model | Interpretation |
|------|-----------|-----------|----------------|
| **Durbin-Watson** | 3.487 | 3.560 | Negative autocorrelation (acceptable) |
| **Breusch-Pagan** | p=0.877 | p=0.024 | Oil: Homoskedastic ✓, Gas: Mild heteroskedasticity |
| **R-squared** | 0.700 | 0.847 | Good model fit |

**Lagged Price Analysis:**
| Lag Period | Oil Correlation | Gas Correlation | Best Model |
|-----------|----------------|-----------------|------------|
| Current (0M) | 0.074 | 0.024 | - |
| 6-Month | **0.089** | **0.037** | **✓ Optimal** |
| 12-Month | 0.089 | 0.037 | Similar to 6M |

**Finding:** 6-month lag optimal (lowest AIC), confirming drilling-to-production cycle duration.

---

### **Clustering Algorithm Performance**

**Elbow Method & Silhouette Analysis:**

| K Clusters | Inertia | Silhouette Score | Recommendation |
|-----------|---------|------------------|----------------|
| 2 | 24.30 | 0.370 | - |
| **3** | 12.30 | **0.384** | **✓ Optimal** |
| 4 | 8.03 | 0.340 | - |
| 5 | 4.68 | 0.301 | Overfitting risk |

**Cluster Characteristics:**
```
Cluster 0 (Major Growth Stable): AK, CA, ND, UT, WY
  - Production Share: 15.9%
  - Growth: 5.8% YoY
  - Volatility: 2.50 (low)
  
Cluster 1 (Major Growth Stable): NM, Offshore
  - Production Share: 68.7% ← DOMINANT
  - Growth: 5.6% YoY
  - Volatility: 2.67 (low)
  
Cluster 2 (Major Growth Volatile): CO, LA, TX
  - Production Share: 15.4%
  - Growth: 5.3% YoY
  - Volatility: 4.60 (high) ← RISK INDICATOR
```

---

### **Anomaly Detection Results**

**Statistical Outliers (Z-Score |Z| > 3):**
- **Gas Price Anomalies:** 4 events (May-Sep 2022: Russia-Ukraine war impact)
- **Oil Price Anomalies:** 0 events
- **Volume Anomalies:** 0 events (production remained stable)

**ML-Based Anomalies (Isolation Forest):**
- **Detection Rate:** 5.6% of dataset (within expected 5% contamination parameter)
- **Top Anomalies:**
  - March 2025 gas spike: +21% MoM (likely forecast uncertainty)
  - October 2021 oil spike: +28.9% MoM (post-Hurricane Ida recovery)
  - May 2020 oil drop: -16.1% MoM (COVID-19 lockdowns)

**Conclusion:** Data quality is excellent; anomalies are real market events, not errors.

---

## 💼 Business Impact & Recommendations

### **For Oilfield Service Companies**

#### **Immediate Actions (0-6 months)**
1. **Capacity Allocation:**
   - Deploy 70% of service capacity to Cluster 1 (NM + Gulf of Mexico)
   - Allocate 20% to Cluster 0 (diversified onshore states)
   - Reserve 10% for Cluster 2 (high-volatility markets with risk premiums)

2. **Service Mix Optimization:**
   - **Onshore Focus:** Horizontal drilling, pressure pumping, completion services
   - **Offshore Focus:** Maintenance contracts (declining new drilling), decommissioning services

3. **Pricing Strategy:**
   - Lock in multi-year contracts (production is price-inelastic, demand is stable)
   - Implement risk premiums in Cluster 2 (volatile production patterns)

#### **Strategic Initiatives (6-24 months)**
4. **Diversification:**
   - Expand onshore capabilities to offset offshore decline risk
   - Invest in digital efficiency solutions (precision drilling, real-time monitoring)
   - Explore adjacencies: geothermal, carbon capture, plug & abandonment

5. **Scenario Planning:**
   - Prepare for 30% offshore decline scenario (highest likelihood, highest impact)
   - Develop workforce redeployment plans (offshore → onshore transition)
   - Build flexible contract structures for price volatility

#### **Long-Term Positioning (2-5 years)**
6. **Technology Investment:**
   - Automation and AI for cost reduction (inelastic demand = focus on margins)
   - Environmental compliance solutions (stricter federal regulations expected)
   - Enhanced recovery techniques for mature fields (Gulf of Mexico)

7. **Market Monitoring:**
   - Track New Mexico Permian activity (706% growth = sustained opportunity)
   - Monitor federal leasing policies (offshore moratoria would accelerate decline)
   - Watch associated gas capture regulations (flaring rate declining to 0.6%)

---

### **For Policy Makers**

1. **Revenue Forecasting:** Use 3-5% annual growth baseline for budget planning
2. **Environmental Regulation:** Flaring rate declining voluntarily (1.91% → 0.61%), indicating market-driven compliance
3. **Energy Transition:** 30% offshore reduction is feasible but requires 5-10 year transition period to avoid service sector disruption

---

### **For Investors**

1. **Sector Exposure:** Federal production represents 15-20% of total U.S. production; offshore concentration creates portfolio concentration risk
2. **Valuation Insights:** Price-inelastic production → revenue stability → lower volatility premiums justified
3. **Growth Outlook:** Modest 3-5% annual growth supports stable returns, not hypergrowth narratives

---

## 📸 Visualizations & Dashboards

### **Exploratory Data Analysis (17 Charts)**

1. Production Trends Over Time
2. Price-Production Correlation (Oil & Gas)
3. Geographic Distribution (Top States)
4. Seasonal Patterns (Monthly Averages)
5. Annual Growth Rates (2016-2024)
6. Onshore vs Offshore Comparison
7. COVID-19 Impact Analysis
8. Measurement Quality by Region
9. Disposition Breakdown
10. Production Value Heatmap
11. Executive Summary Dashboard
12. Lagged Price Correlation
13. Price Regime Analysis
14. Offshore Regions Breakdown
15. Land Ownership Class Distribution
16. Flaring & Venting Trends
17. Price Elasticity Visualization

**Storage Location:** `/visualizations/*.png`

---

### **Advanced Analytics Visualizations**

18. Time Series Decomposition (Trend, Seasonal, Residual)
19. Forecast Comparison (SARIMA vs Prophet)
20. Model Performance Metrics
21. Future Forecast 2025-2026 (with confidence intervals)
22. Elasticity Regression Diagnostics
23. Scenario Comparison (4 scenarios)
24. Regional Clustering (PCA visualization)
25. Anomaly Detection Analysis

**Storage Location:** `/forecasting/*.png`, `/elasticity/*.png`, `/scenarios/*.png`, `/clustering/*.png`, `/anomalies/*.png`

---

### **Power BI Interactive Dashboard**

**6-Page Dashboard Features:**
- **Page 1:** Executive Overview (KPIs, trends, geography)
- **Page 2:** Production Deep Dive (temporal analysis, seasonality)
- **Page 3:** Price-Production Dynamics (correlation, elasticity)
- **Page 4:** Geographic Analysis (state rankings, onshore/offshore)
- **Page 5:** Forecasts & Scenarios (2025-2026 projections, risk assessment)
- **Page 6:** Market Segmentation (clustering, service strategies)

**Interactive Features:**
- Date range slicers
- Commodity filters (Oil/Gas/Both)
- Geographic drill-through
- Scenario comparison toggles
- Cross-filtering across all visuals

**File:** `/PowerBI/Federal_Oil_Gas_Dashboard.pbix`

![**[INSERT: coming soon Power BI Dashboard Screenshot]**](screenshots/powerbi_dashboard_preview.png)

---

## 📁 Project Structure
```
Federal-Oil-Gas-Analysis/
│
├── data/                                  # Raw and processed datasets
│   ├── production_sales_features.csv     # Main analysis dataset
│   ├── eda_monthly_production.csv        # Monthly aggregated data
│   ├── eda_geographic_summary.csv        # Geographic analysis
│   └── [10+ additional CSV files]
│
├── notebooks/                             # Jupyter notebooks
│   ├── 01_data_preparation.ipynb
│   ├── 02_exploratory_analysis.ipynb
│   ├── 03_time_series_forecasting.ipynb
│   ├── 04_price_elasticity.ipynb
│   ├── 05_scenario_modeling.ipynb
│   ├── 06_clustering_analysis.ipynb
│   └── 07_anomaly_detection.ipynb
│
├── visualizations/                        # EDA charts (17 PNG files)
│   ├── 01_production_trends.png
│   ├── 02_price_production_correlation.png
│   └── [15+ additional visualizations]
│
├── forecasting/                           # Forecasting outputs
│   ├── model_comparison_test_performance.png
│   ├── future_forecast_2025_2026.png
│   ├── production_forecast_2025_2026.csv
│   └── diagnostics/
│
├── elasticity/                            # Elasticity analysis
│   ├── price_elasticity_analysis.png
│   ├── elasticity_summary.csv
│   └── regional_elasticity.csv
│
├── scenarios/                             # Scenario modeling
│   ├── scenario_comparison.png
│   ├── scenario_production_forecast.csv
│   └── business_impact_analysis.csv
│
├── clustering/                            # Clustering results
│   ├── regional_clustering_analysis.png
│   ├── state_cluster_assignments.csv
│   └── cluster_business_strategies.csv
│
├── anomalies/                             # Anomaly detection
│   ├── anomaly_detection_analysis.png
│   ├── zscore_anomalies.csv
│   └── production_events.csv
│
├── PowerBI/                               # Power BI dashboard
│   └── Federal_Oil_Gas_Dashboard.pbix
│
├── reports/                               # Final deliverables
│   ├── Executive_Summary.pdf
│   ├── Technical_Report.pdf
│   └── Presentation.pptx
│
├── requirements.txt                       # Python dependencies
├── README.md                              # This file
└── LICENSE                                # MIT License
```

---

## 🚀 How to Run

### **Prerequisites**
- Python 3.9+
- Power BI Desktop (for dashboard)
- Git (for cloning)

### **Installation**
```bash
# Clone the repository
git clone https://github.com/yourusername/federal-oil-gas-analysis.git
cd federal-oil-gas-analysis

# Create virtual environment
python -
