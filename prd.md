# Product Requirements Document (PRD)
## Universal EDA (Exploratory Data Analysis) Application

---

## 1. Executive Summary

A comprehensive, user-friendly web application built with **Streamlit** that enables users to perform Exploratory Data Analysis (EDA) on datasets of any format, including structured data with or without time series components. The application provides interactive visualizations powered by **Plotly** and allows users to export analysis results in multiple formats (PNG, SVG, animated GIFs).

---

## 2. Problem Statement

Data analysts and researchers often work with datasets in various formats and structures. Currently, they must:
- Use different tools for different file formats
- Write custom code for each EDA task
- Struggle with time series vs. non-time series analysis
- Manually export visualizations in required formats

This application solves these pain points by providing a **unified, no-code EDA platform**.

---

## 3. Goals & Objectives

| Goal | Success Metric |
|------|----------------|
| Support multiple file formats | ≥10 file formats supported |
| Automatic data type detection | 95% accuracy in column type inference |
| Interactive visualizations | All charts are zoomable, pannable, hoverable |
| Export capabilities | PNG, SVG, and animated exports available |
| Time series detection | Auto-detect and offer time series specific analysis |
| User-friendly interface | No coding required for basic EDA |

---

## 4. Target Users

- **Data Analysts** – Quick dataset exploration
- **Business Users** – Non-technical stakeholders needing insights
- **Researchers** – Academic/scientific data exploration
- **Students** – Learning EDA concepts
- **Data Scientists** – Rapid prototyping before deep analysis

---

## 5. Functional Requirements

### 5.1 File Upload & Parsing

| Format | Extension | Library |
|--------|-----------|---------|
| CSV | `.csv` | pandas |
| Excel | `.xlsx`, `.xls` | openpyxl, xlrd |
| OpenDocument | `.ods` | odfpy |
| Text/TSV | `.txt`, `.tsv` | pandas |
| JSON | `.json` | pandas |
| HTML Tables | `.html` | pandas, BeautifulSoup |
| PDF Tables | `.pdf` | tabula-py, pdfplumber |
| Word Tables | `.docx` | python-docx |
| Parquet | `.parquet` | pyarrow |
| Feather | `.feather` | pyarrow |

> [!NOTE]
> PDF and Word document parsing will extract **tabular data only**. Free-form text extraction is out of scope for v1.

### 5.2 Data Preview & Summary

- **Head/Tail View** – Display first/last N rows
- **Shape** – Rows × Columns count
- **Data Types** – Column-wise dtype information
- **Memory Usage** – Dataset memory footprint
- **Descriptive Statistics** – Mean, median, std, quartiles, min, max
- **Missing Values** – Count and percentage per column
- **Unique Values** – Cardinality per column
- **Duplicate Detection** – Identify and flag duplicate rows

### 5.3 Data Type Detection & Classification

| Data Type | Detection Method |
|-----------|------------------|
| Numeric (int/float) | pandas dtype check |
| Categorical | Low cardinality detection |
| DateTime | `pd.to_datetime` parsing |
| Text/String | Object dtype with high cardinality |
| Boolean | Binary value detection |

### 5.4 Time Series Detection & Analysis

**Auto-Detection Criteria:**
- Column with datetime dtype
- Monotonically increasing/decreasing datetime values
- Regular or irregular time intervals

**Time Series Specific Features:**
- Trend analysis
- Seasonality decomposition
- Rolling statistics (moving average, moving std)
- Lag analysis
- Autocorrelation plots (ACF/PACF)
- Resampling options (hourly, daily, weekly, monthly)

### 5.5 Visualizations

#### Univariate Analysis
| Chart Type | Use Case | Library |
|------------|----------|---------|
| Histogram | Numeric distribution | Plotly |
| Box Plot | Outlier detection | Plotly |
| Violin Plot | Distribution shape | Plotly |
| Bar Chart | Categorical frequency | Plotly |
| Pie Chart | Category proportions | Plotly |
| KDE Plot | Density estimation | Plotly |

#### Bivariate Analysis
| Chart Type | Use Case | Library |
|------------|----------|---------|
| Scatter Plot | Numeric vs Numeric | Plotly |
| Line Chart | Time series trends | Plotly |
| Grouped Bar | Category comparison | Plotly |
| Heatmap | Correlation matrix | Plotly |
| Pair Plot | Multi-variable relationships | Plotly |

#### Multivariate Analysis
| Chart Type | Use Case | Library |
|------------|----------|---------|
| 3D Scatter | Three numeric variables | Plotly |
| Parallel Coordinates | High-dimensional data | Plotly |
| Bubble Chart | Three+ variables | Plotly |
| Sunburst | Hierarchical categories | Plotly |
| Treemap | Part-to-whole relationships | Plotly |

#### Time Series Specific
| Chart Type | Use Case | Library |
|------------|----------|---------|
| Line with Range Slider | Interactive time navigation | Plotly |
| Candlestick | Financial data (OHLC) | Plotly |
| Animated Line | Time evolution | Plotly |
| Area Chart | Cumulative trends | Plotly |

### 5.6 Export Functionality

| Export Type | Format | Method |
|-------------|--------|--------|
| Static Image | PNG | `plotly.io.write_image()` |
| Vector Graphics | SVG | `plotly.io.write_image()` |
| Interactive HTML | HTML | `plotly.io.write_html()` |
| Animation | GIF/MP4 | `plotly.express` + `imageio` |
| Report | PDF | `reportlab` or `weasyprint` |
| Data Export | CSV/Excel | `pandas.to_csv/to_excel` |

---

## 6. Non-Functional Requirements

| Requirement | Specification |
|-------------|---------------|
| **Performance** | Handle datasets up to 1M rows |
| **Responsiveness** | Chart rendering < 3 seconds |
| **Browser Support** | Chrome, Firefox, Edge, Safari |
| **Accessibility** | WCAG 2.1 AA compliance for UI |
| **Security** | No data persistence; session-based only |

---

## 7. Technical Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    STREAMLIT UI                         │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────┐  │
│  │ File Upload │  │  Analysis   │  │ Visualization   │  │
│  │   Module    │  │   Panel     │  │    Gallery      │  │
│  └──────┬──────┘  └──────┬──────┘  └────────┬────────┘  │
└─────────┼────────────────┼──────────────────┼───────────┘
          │                │                  │
          ▼                ▼                  ▼
┌─────────────────────────────────────────────────────────┐
│                   BACKEND MODULES                        │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐   │
│  │ File Parser  │  │ EDA Engine   │  │ Viz Engine   │   │
│  │  (pandas,    │  │  (numpy,     │  │  (plotly,    │   │
│  │  tabula,     │  │  scipy,      │  │  kaleido)    │   │
│  │  pdfplumber) │  │  statsmodels)│  │              │   │
│  └──────────────┘  └──────────────┘  └──────────────┘   │
└─────────────────────────────────────────────────────────┘
          │                │                  │
          ▼                ▼                  ▼
┌─────────────────────────────────────────────────────────┐
│               EXPORT & DOWNLOAD MODULE                   │
│         PNG │ SVG │ HTML │ GIF │ CSV │ PDF               │
└─────────────────────────────────────────────────────────┘
```

---

## 8. Technology Stack

| Layer | Technology |
|-------|------------|
| **Frontend** | Streamlit |
| **Visualization** | Plotly, Plotly Express |
| **Data Processing** | Pandas, NumPy |
| **Statistical Analysis** | SciPy, Statsmodels |
| **File Parsing** | openpyxl, xlrd, odfpy, tabula-py, pdfplumber, python-docx, BeautifulSoup |
| **Image Export** | Kaleido, Pillow, imageio |
| **Environment** | Python 3.10+, venv (ag_env) |

---

## 9. User Interface Wireframe

```
┌────────────────────────────────────────────────────────────────┐
│  🔬 Universal EDA Application                    [Theme Toggle]│
├────────────────────────────────────────────────────────────────┤
│ ┌──────────────────┐  ┌──────────────────────────────────────┐ │
│ │   SIDEBAR        │  │          MAIN CONTENT                │ │
│ │                  │  │                                      │ │
│ │ 📁 Upload File   │  │  ┌──────────────────────────────┐    │ │
│ │ [Browse Files]   │  │  │    DATA PREVIEW              │    │ │
│ │                  │  │  │    First 10 rows...          │    │ │
│ │ ─────────────    │  │  └──────────────────────────────┘    │ │
│ │                  │  │                                      │ │
│ │ 📊 Analysis Type │  │  ┌──────────────────────────────┐    │ │
│ │ ○ Univariate     │  │  │    STATISTICS SUMMARY        │    │ │
│ │ ○ Bivariate      │  │  │    Mean, Median, Std...      │    │ │
│ │ ○ Multivariate   │  │  └──────────────────────────────┘    │ │
│ │ ○ Time Series    │  │                                      │ │
│ │                  │  │  ┌──────────────────────────────┐    │ │
│ │ ─────────────    │  │  │    VISUALIZATION             │    │ │
│ │                  │  │  │    [Interactive Plotly Chart]│    │ │
│ │ 🎨 Chart Type    │  │  │                              │    │ │
│ │ [Dropdown ▼]     │  │  │    📥 Download: PNG|SVG|HTML │    │ │
│ │                  │  │  └──────────────────────────────┘    │ │
│ │ ─────────────    │  │                                      │ │
│ │                  │  │  ┌──────────────────────────────┐    │ │
│ │ ⚙️ Options       │  │  │    EXPORT CENTER             │    │ │
│ │ □ Show Grid      │  │  │    [Download Report] [Data]  │    │ │
│ │ □ Show Legend    │  │  └──────────────────────────────┘    │ │
│ └──────────────────┘  └──────────────────────────────────────┘ │
└────────────────────────────────────────────────────────────────┘
```

---

## 10. Development Phases

### Phase 1: Foundation (Week 1)
- [x] Create PRD document
- [ ] Set up virtual environment (`ag_env`)
- [ ] Install dependencies
- [ ] Create project structure
- [ ] Implement file upload module

### Phase 2: Core Features (Week 2-3)
- [ ] Build data parsing for all formats
- [ ] Implement data preview & statistics
- [ ] Create data type detection engine
- [ ] Build time series detection

### Phase 3: Visualizations (Week 3-4)
- [ ] Implement univariate charts
- [ ] Implement bivariate charts
- [ ] Implement multivariate charts
- [ ] Add time series specific charts

### Phase 4: Export & Polish (Week 5)
- [ ] Implement PNG/SVG export
- [ ] Add animated GIF export
- [ ] Create downloadable reports
- [ ] UI/UX refinements

### Phase 5: Testing & Launch (Week 6)
- [ ] Unit testing
- [ ] Integration testing
- [ ] User acceptance testing
- [ ] Documentation
- [ ] Deployment

---

## 11. Dependencies (requirements.txt)

```
# Core Framework
streamlit>=1.30.0

# Data Processing
pandas>=2.0.0
numpy>=1.24.0

# Visualization
plotly>=5.18.0
kaleido>=0.2.1

# Statistical Analysis
scipy>=1.11.0
statsmodels>=0.14.0

# File Format Support
openpyxl>=3.1.0
xlrd>=2.0.0
odfpy>=1.4.1
tabula-py>=2.8.0
pdfplumber>=0.10.0
python-docx>=1.0.0
beautifulsoup4>=4.12.0
lxml>=4.9.0
pyarrow>=14.0.0

# Image/Animation Export
Pillow>=10.0.0
imageio>=2.33.0

# Utilities
chardet>=5.2.0
python-magic>=0.4.27
```

---

## 12. Project Structure

```
day_27_anti_gravity/
├── ag_env/                    # Virtual environment
├── app/
│   ├── __init__.py
│   ├── main.py                # Streamlit entry point
│   ├── config.py              # App configuration
│   ├── components/
│   │   ├── __init__.py
│   │   ├── sidebar.py         # Sidebar UI
│   │   ├── data_preview.py    # Data preview component
│   │   ├── statistics.py      # Stats display
│   │   └── export.py          # Export buttons
│   ├── modules/
│   │   ├── __init__.py
│   │   ├── file_parser.py     # Multi-format file parser
│   │   ├── eda_engine.py      # Core EDA logic
│   │   ├── time_series.py     # Time series analysis
│   │   └── viz_engine.py      # Visualization generator
│   └── utils/
│       ├── __init__.py
│       ├── helpers.py         # Utility functions
│       └── constants.py       # App constants
├── assets/
│   └── styles.css             # Custom CSS
├── tests/
│   ├── __init__.py
│   ├── test_parser.py
│   ├── test_eda.py
│   └── test_export.py
├── prd.md                     # This document
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 13. Success Criteria

| Criteria | Target |
|----------|--------|
| File format support | 10+ formats |
| Chart types available | 15+ chart types |
| Export formats | PNG, SVG, HTML, GIF |
| Page load time | < 5 seconds |
| Chart render time | < 3 seconds |
| Max dataset size | 1M rows |

---

## 14. Risks & Mitigations

| Risk | Impact | Mitigation |
|------|--------|------------|
| PDF parsing accuracy | Medium | Use multiple parsers (tabula + pdfplumber) |
| Large file performance | High | Implement chunked loading, sampling |
| Animation export size | Medium | Limit frame count, compress output |
| Browser memory limits | High | Downsample for visualization only |

---

## 15. Out of Scope (v1)

- Machine Learning model training
- Real-time data streaming
- Database connections
- User authentication
- Cloud storage integration
- Collaborative features

---

## 16. Future Enhancements (v2+)

- AI-powered insight generation
- Natural language queries
- Automated report generation
- Database/API connections
- Custom plugin system
- Team collaboration features

---

> [!IMPORTANT]
> **Next Steps:**
> 1. Review and approve this PRD
> 2. Create virtual environment (`ag_env`)
> 3. Install dependencies
> 4. Begin Phase 1 implementation

---

*Document Version: 1.0*  
*Created: January 15, 2026*  
*Author: AI Assistant*
