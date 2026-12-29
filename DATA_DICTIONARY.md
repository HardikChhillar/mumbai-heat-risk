# 📖 Data Dictionary - Mumbai Urban Heat Resilience Analysis

**Complete field definitions for all generated CSV files**

---

## 📁 FILE INDEX

1. [enhanced_heat_resilience_analysis.csv](#1-enhanced_heat_resilience_analysiscsv) - 27,789 grids
2. [enhanced_high_risk_zones.csv](#2-enhanced_high_risk_zonescsv) - 11 grids
3. [building_morphology_energy_metrics.csv](#3-building_morphology_energy_metricscsv) - 272,471 buildings
4. [grid_uhi_morphology_analysis.csv](#4-grid_uhi_morphology_analysiscsv) - 27,789 grids
5. [urban_planning_recommendations.csv](#5-urban_planning_recommendationscsv) - 27,789 grids
6. [vif_multicollinearity_analysis.csv](#6-vif_multicollinearity_analysiscsv) - 9 features
7. [building_energy_metrics.csv](#7-building_energy_metricscsv) - 272,471 buildings
8. [heat_resilience_analysis.csv](#8-heat_resilience_analysiscsv) - 27,789 grids
9. [My_District_Data.csv](#9-my_district_datacsv) - 272,471 buildings (source)

---

## 1. enhanced_heat_resilience_analysis.csv

**Description:** Comprehensive grid-level analysis with 5-component enhanced heat risk model

**Rows:** 27,789 grid cells (100m × 100m)

### Core Identifiers

| Field | Type | Description | Example |
|-------|------|-------------|---------|
| `grid_id` | String | Unique grid cell identifier (lat_lon format) | "21156_80880" |
| `latitude` | Float | Grid centroid latitude (decimal degrees) | 19.2636 |
| `longitude` | Float | Grid centroid longitude (decimal degrees) | 72.8672 |
| `landuse` | String | Dominant land use type in grid | "Commercial / Retail" |

### Building Aggregates

| Field | Type | Description | Range | Unit |
|-------|------|-------------|-------|------|
| `total_built_up` | Float | Sum of all building volumes in grid | 0.61 - 434,847 | m³ |
| `area_in_meters` | Float | Sum of all building footprints | 0.61 - 43,485 | m² |
| `building_floor` | Float | Average number of floors | 1.0 - 33.0 | floors |
| `building_density` | Int | Count of buildings per grid | 1 - 151 | buildings |

### Simple Heat Risk Model (4 components)

| Field | Type | Description | Range |
|-------|------|-------------|-------|
| `grid_fsi` | Float | Floor Space Index (volume/area/height) | 0.001 - 43.49 |
| `landuse_weight` | Float | Heat generation factor by land use | 0.1 - 1.0 |
| `fsi_norm` | Float | Normalized FSI (0-1 scale) | 0.0 - 1.0 |
| `density_norm` | Float | Normalized building density | 0.0 - 1.0 |
| `height_norm` | Float | Normalized floor count | 0.0 - 1.0 |
| `heat_risk_score` | Float | Simple weighted score (0.4×FSI + 0.3×density + 0.2×height + 0.1×landuse) | 0.0 - 1.0 |
| `risk_category` | String | Risk classification | "Low", "Medium", "High", "Very High" |

### Enhanced Heat Risk Model - Component A: FSI (30%)

| Field | Type | Description | Formula |
|-------|------|-------------|---------|
| `fsi_normalized` | Float | Min-max normalized FSI | (FSI - min) / (max - min) |
| `fsi_multiplier` | Float | Density-based heat trap factor | 0.6 (<1.0), 1.0 (1-2), 1.4 (2-3.5), 1.8 (>3.5) |
| `fsi_component` | Float | FSI contribution to heat risk | fsi_normalized × fsi_multiplier |

### Enhanced Model - Component B: Density (25%)

| Field | Type | Description | Range |
|-------|------|-------------|-------|
| `landuse_density_factor` | Float | Activity intensity by land use | 0.5 - 1.5 |
| `density_ratio` | Float | Built-up area / grid area (10,000 m²) | 0.0 - 43.5 |
| `density_component` | Float | Density × land use factor | 0.0 - 65.2 |
| `density_component_norm` | Float | Normalized density component | 0.0 - 1.0 |

### Enhanced Model - Component C: Morphology (20%)

| Field | Type | Description | Interpretation |
|-------|------|-------------|----------------|
| `morphology_component` | Float | Sky view & building shape metric | 0.0 (open) - 1.0 (enclosed) |
| `sky_view_factor_proxy` | Float | Openness to sky approximation | 0.0 (no sky) - 1.0 (fully open) |

**Calculation:**  
`morphology_component = 0.5 × perimeter_area_norm + 0.5 × (1 - sky_view_factor)`

### Enhanced Model - Component D: Land Use (15%)

| Field | Type | Description | Range |
|-------|------|-------------|-------|
| `landuse_base_score` | Float | Heat generation potential | 0.3 (green) - 1.5 (industrial) |
| `activity_intensity` | Float | Occupancy multiplier | 1.1 - 4.3 |
| `landuse_component` | Float | Base score × activity intensity | 0.33 - 6.45 |
| `landuse_component_norm` | Float | Normalized land use component | 0.0 - 1.0 |

**Land Use Base Scores:**
- Industrial: 1.5
- Commercial/Retail: 1.3
- Transportation: 1.2
- Public/Institutional: 1.1
- Residential: 1.0 (baseline)
- Miscellaneous: 0.8
- Recreation/Green Space: 0.3

### Enhanced Model - Component E: Exposure (10%)

| Field | Type | Description | Range |
|-------|------|-------------|-------|
| `exposure_component` | Float | Building quality & age proxy | 0.01 - 0.57 |
| `building_age_proxy` | Float | Estimated age factor (1 - avg confidence) | 0.0 - 1.0 |

### Final Heat Risk Scores

| Field | Type | Description | Formula |
|-------|------|-------------|---------|
| `enhanced_heat_risk_score` | Float | Weighted 5-component score | 0.30×A + 0.25×B + 0.20×C + 0.15×D + 0.10×E |
| `enhanced_heat_risk_score_norm` | Float | Normalized to 0-1 scale | (score - min) / (max - min) |
| `enhanced_risk_category` | String | Risk classification | "Low", "Medium", "High", "Very High" |

**Risk Thresholds:**
- Low: 0.00 - 0.25
- Medium: 0.25 - 0.50
- High: 0.50 - 0.75
- Very High: 0.75 - 1.00

---

## 2. enhanced_high_risk_zones.csv

**Description:** Subset of grids with High or Very High risk (intervention priorities)

**Rows:** 11 critical zones

**Fields:** Same as enhanced_heat_resilience_analysis.csv

**Filter:** `enhanced_risk_category IN ('High', 'Very High')`

---

## 3. building_morphology_energy_metrics.csv

**Description:** Individual building analysis with 23+ morphology and energy metrics

**Rows:** 272,471 buildings

### Source Data (from My_District_Data.csv)

| Field | Type | Description | Unit |
|-------|------|-------------|------|
| `latitude` | Float | Building centroid latitude | decimal degrees |
| `longitude` | Float | Building centroid longitude | decimal degrees |
| `area_in_meters` | Float | Building footprint area | m² |
| `perimeter` | Float | Building outline perimeter | m |
| `building_height` | Float | Building height | m |
| `building_floor` | Int | Number of floors | floors |
| `landuse` | String | Building land use type | category |
| `total_built_up` | Float | Building volume (footprint × height) | m³ |
| `is_predicted` | Boolean | True if ML-predicted, False if OSM | True/False |
| `prediction_confidence` | Float | ML confidence score (0-1) | 0.0 - 1.0 |

### Derived Features

| Field | Type | Description | Formula |
|-------|------|-------------|---------|
| `grid_id` | String | Assigned grid cell | Calculated from lat/lon |
| `fsi_individual` | Float | Building-level FSI | volume / (footprint × height) |

### Shape Coefficient Analysis

| Field | Type | Description | Impact | Range |
|-------|------|-------------|--------|-------|
| `roof_area` | Float | Top surface area | = footprint | m² |
| `wall_area` | Float | Vertical envelope area | perimeter × height | m² |
| `total_surface` | Float | Building envelope | roof + walls | m² |
| `volume` | Float | Building volume | footprint × height | m³ |
| `shape_coefficient` | Float | Surface-to-volume ratio (SC) | total_surface / volume | 0.06 - 3.85 |
| `thermal_class_sc` | String | SC efficiency category | See below | category |
| `cooling_load_multiplier` | Float | Cooling penalty factor | 1 + (SC - 0.35) × 0.8 | 1.0 - 3.6 |

**Thermal Classifications (SC):**
- Highly Compact: SC < 0.30 (optimal)
- Compact: 0.30 ≤ SC < 0.50
- Moderate: 0.50 ≤ SC < 0.75
- Inefficient: 0.75 ≤ SC < 1.00
- Highly Inefficient: SC ≥ 1.00 (25% higher heating loads)

### Compactness Index (European Standard)

| Field | Type | Description | Formula | Range |
|-------|------|-------------|---------|-------|
| `compactness_index` | Float | Volume-to-surface ratio (C) | volume / total_surface | 0.26 - 15.45 |
| `compactness_class` | String | Compactness category | See below | category |

**Compactness Classifications:**
- Excellent: C ≥ 1.25 (high-rise towers)
- Good: 0.70 ≤ C < 1.25 (multi-story blocks)
- Fair: 0.35 ≤ C < 0.70 (2-story houses)
- Poor: C < 0.35 (low-rise sprawl)

### Perimeter-to-Area Ratio

| Field | Type | Description | Range |
|-------|------|-------------|-------|
| `perimeter_area_ratio` | Float | Envelope complexity (PAR) | 0.03 - 3.56 |
| `thermal_inefficiency_index` | Float | PAR × height (heat loss) | 0.11 - 135.3 |
| `envelope_heat_loss_mult` | Float | Base heat loss multiplier | 1.0 - 3.9 |
| `par_efficiency` | String | PAR efficiency category | See below |

**PAR Efficiency:**
- Highly Efficient: PAR < 0.15 (compact squares)
- Moderate: 0.15 ≤ PAR < 0.25
- Inefficient: 0.25 ≤ PAR < 0.40
- Highly Inefficient: PAR ≥ 0.40 (complex shapes)

### Floor-to-Envelope Ratio

| Field | Type | Description | Range |
|-------|------|-------------|-------|
| `floor_envelope_ratio` | Float | Economic efficiency (F/E) | 0.07 - 5.04 |
| `fe_efficiency_score` | Float | Normalized F/E score | 0.0 - 2.0 |
| `required_rvalue_multiplier` | Float | Insulation requirement | 0.2 - 14.8 |

**Interpretation:** Higher F/E = more economical (more usable space per envelope area)

### Building Height Effects

| Field | Type | Description | Range |
|-------|------|-------------|-------|
| `height_cooling_factor` | Float | Effective temp reduction | 0.80 - 0.95 |
| `summer_cooling_penalty` | Float | Summer AC multiplier | 1.0 - 1.4 |
| `winter_heating_benefit` | Float | Winter savings factor | 0.75 - 1.0 |
| `annual_energy_factor` | Float | Weighted annual impact | 0.86 - 1.24 |

**Research:** Outdoor temp on 30th floor is ~0.65°C lower than ground level

### FSI Heat Multipliers

| Field | Type | Description | Formula |
|-------|------|-------------|---------|
| `fsi_heat_multiplier_nl` | Float | Non-linear FSI heat factor | See below |

**Non-Linear Scaling:**
- FSI < 1.0: `multiplier = FSI^0.8` (sub-linear, 0.8-1.0)
- 1.0 ≤ FSI < 2.5: `multiplier = FSI^1.0` (linear, 1.0-2.5)
- FSI ≥ 2.5: `multiplier = FSI^1.3` (super-linear, 3.7-94.2)

### Energy Consumption Score

| Field | Type | Description | Range |
|-------|------|-------------|-------|
| `energy_consumption_score` | Float | Comprehensive energy metric | 0.03 - 0.84 |
| `energy_performance` | String | Performance category | "Excellent", "Good", "Fair", "Poor" |
| `annual_energy_penalty_kwh` | Float | Estimated annual penalty | kWh/year |

**Energy Score Components (weighted):**
- Shape Coefficient: 35%
- FSI Heat Multiplier: 25%
- Building Height: 20%
- Compactness Index: 15%
- Land Use Type: 5%

---

## 4. grid_uhi_morphology_analysis.csv

**Description:** Urban Heat Island analysis with street canyon effects

**Rows:** 27,789 grids

| Field | Type | Description | Range |
|-------|------|-------------|-------|
| `grid_id` | String | Grid identifier | "XXXXX_YYYYY" |
| `building_height` | Float | Average building height | 3.0 - 52.3 m |
| `building_floor` | Float | Average floor count | 1.0 - 33.0 |
| `area_in_meters` | Float | Average footprint | 7.6 - 8113.6 m² |
| `perimeter` | Float | Average perimeter | 13.3 - 531.3 m |
| `latitude` | Float | Grid centroid lat | decimal degrees |
| `longitude` | Float | Grid centroid lon | decimal degrees |
| `landuse` | String | Dominant land use | category |
| `avg_spacing` | Float | Average building spacing | 1.0 - 500.0 m |
| `canyon_index` | Float | Height-to-width aspect ratio (AR) | 0.01 - 52.3 |
| `ar_thermal_class` | String | Canyon thermal category | See below |
| `uhi_multiplier` | Float | UHI intensity factor | 0.7 - 1.6 |
| `fsi_heat_multiplier_nl` | Float | Non-linear FSI heat factor | 0.6 - 94.2 |

**Aspect Ratio Classifications:**
- Shallow Canyon: AR < 0.5 (UHI 0.7×, low shading)
- Moderate Canyon: 0.5 ≤ AR < 1.0 (UHI 1.0×, balanced)
- Deep Canyon: 1.0 ≤ AR < 2.0 (UHI 1.4×, trapped heat)
- Very Deep Canyon: 2.0 ≤ AR < 3.5 (UHI 1.6×, poor ventilation)
- Extreme Canyon: AR ≥ 3.5 (UHI 1.2×, intensity decreases)

**Research Insight:** Beyond AR ~3.5, UHI paradoxically decreases due to increased shading

---

## 5. urban_planning_recommendations.csv

**Description:** Grid-level intervention strategies

**Rows:** 27,789 grids

| Field | Type | Description |
|-------|------|-------------|
| `grid_id` | String | Grid identifier |
| `risk_category` | String | Current risk level ("Low", "Medium", "High", "Very High") |
| `recommendations` | String | Comma-separated list of interventions |

**Sample Recommendations:**
- "Implement cool roofs, increase urban greenery"
- "FSI cap at 3.5, building setback regulations"
- "Strategic demolition, ventilation corridors"
- "Green infrastructure, reflective pavements"

---

## 6. vif_multicollinearity_analysis.csv

**Description:** Variance Inflation Factor analysis for ML feature selection

**Rows:** 9 features

| Field | Type | Description | Range |
|-------|------|-------------|-------|
| `Feature` | String | Column name from building dataset | - |
| `VIF` | Float | Variance Inflation Factor | 1.0 - ∞ |
| `Status` | String | Collinearity severity | "Acceptable", "High", "Severe" |

**VIF Interpretation:**
- VIF = 1: No correlation (ideal)
- 1 < VIF < 5: Moderate correlation (acceptable)
- 5 ≤ VIF < 10: High correlation (⚠️ consider removing)
- VIF ≥ 10: Severe multicollinearity (❌ remove feature)

**Recommended Features (VIF < 5):**
- `total_built_up` (VIF = 3.78)
- `area_in_meters` (VIF = 3.19)

---

## 7. building_energy_metrics.csv

**Description:** Simplified building-level energy performance

**Rows:** 272,471 buildings

**Fields:** Subset of building_morphology_energy_metrics.csv focusing on:
- Core identifiers (lat, lon, landuse)
- Energy consumption score
- Energy performance category
- Annual penalty estimate
- Key morphology metrics (SC, C, PAR, F/E)

---

## 8. heat_resilience_analysis.csv

**Description:** Simple 4-component heat risk model (baseline comparison)

**Rows:** 27,789 grids

**Fields:** Subset of enhanced_heat_resilience_analysis.csv with:
- Simple model components (FSI, density, height, landuse)
- Simple risk score (0.4×FSI + 0.3×density + 0.2×height + 0.1×landuse)
- Risk category (Low/Medium/High/Very High)
- Basic grid metrics

**Purpose:** Benchmark for comparing simple vs. enhanced models (correlation = 0.641)

---

## 9. My_District_Data.csv

**Description:** Raw Mumbai building dataset (source data)

**Rows:** 272,471 buildings

| Field | Type | Description | Source |
|-------|------|-------------|--------|
| `latitude` | Float | Building centroid lat | OSM/ML |
| `longitude` | Float | Building centroid lon | OSM/ML |
| `area_in_meters` | Float | Footprint area (m²) | OSM/ML |
| `confidence` | Float | Data quality score (0-1) | ML model |
| `geometry` | String | WKT polygon coordinates | OSM |
| `full_plus_code` | String | Open Location Code | Google |
| `perimeter` | Float | Building outline (m) | Calculated |
| `building_height` | Float | Height (m) | OSM/ML |
| `building_floor` | Int | Number of floors | OSM/ML |
| `landuse` | String | Land use category | OSM/ML |
| `total_built_up` | Float | Volume (m³) | Calculated |
| `state_name` | String | State name | "MAHARASHTRA" |
| `district_name` | String | District name | "Mumbai_further" |
| `is_predicted` | Boolean | True if ML-imputed | ML flag |
| `prediction_confidence` | Float | ML confidence (0-1) | ML model |

**Data Sources:**
- OpenStreetMap (OSM): 153,804 buildings (56.4%)
- Machine Learning (ML): 118,667 buildings (43.6%)

---

## 📊 COMMON FIELD RANGES

### Spatial
- **Latitude:** 18.90 - 19.30 (Mumbai bounds)
- **Longitude:** 72.78 - 72.99 (Mumbai bounds)
- **Grid Size:** 100m × 100m (0.0009° × 0.0009°)

### Building Dimensions
- **Height:** 1.5m - 98.8m (avg: 8.0m)
- **Floors:** 1 - 33 (avg: 2.5)
- **Footprint:** 0.6m² - 30,458m² (avg: 135m²)
- **Volume:** 0.9m³ - 300,000m³ (avg: 1,080m³)

### Heat Risk
- **FSI:** 0.001 - 43.5 (avg: 0.73)
- **Simple Risk:** 0.0 - 1.0 (avg: 0.11)
- **Enhanced Risk:** 0.0 - 1.0 (avg: 0.10)
- **UHI Multiplier:** 0.7× - 1.6×

### Energy
- **Energy Score:** 0.03 - 0.84 (avg: 0.17)
- **Annual Penalty:** 0 - 50,000+ kWh (total: 139 GWh)
- **Cooling Load:** 1.0× - 3.6× (avg: 1.3×)

---

## 🔍 DATA QUALITY NOTES

### Coverage
- **Geographic:** 100% Mumbai district buildings
- **Completeness:** All 272,471 buildings have core fields
- **Missing Values:** <0.1% for derived metrics

### Accuracy
- **OSM Buildings:** High confidence (avg 0.83)
- **ML Predictions:** Variable confidence (avg 0.75)
- **Low Confidence (<0.5):** 17,916 buildings (6.6% of total)

### Validation
- **Statistical Tests:** All p < 0.001 (land use differences)
- **Model Correlation:** 0.641 (simple vs enhanced)
- **Spatial Consistency:** 99.8% buildings assigned to grids

---

## 📝 NOTES

### Calculated Fields
All derived metrics (FSI, shape coefficient, etc.) are calculated from raw data and should **not** be edited manually.

### Land Use Categories
Standardized to 7 categories:
1. Residential
2. Commercial / Retail
3. Industrial
4. Public / Institutional
5. Transportation
6. Recreation & Green Space
7. Miscellaneous

### Grid ID Format
`<latitude_index>_<longitude_index>` (e.g., "21156_80880")
- Latitude index: `int(lat / 0.0009)`
- Longitude index: `int(lon / 0.0009)`

### Confidence Scores
- **1.0:** OSM-sourced (ground truth)
- **0.7-0.9:** High confidence ML prediction
- **0.5-0.7:** Medium confidence ML prediction
- **<0.5:** Low confidence (field verification recommended)

---

**Version:** 1.0  
**Last Updated:** January 20, 2026  
**Maintained By:** Mumbai Urban Heat Resilience Project  

---

*For technical questions about field definitions, see README.md or contact the project team.*
