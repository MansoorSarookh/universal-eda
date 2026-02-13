# 🔬 Universal EDA Application

A comprehensive Exploratory Data Analysis (EDA) tool built with Streamlit and Plotly. Analyze any dataset with interactive visualizations and export capabilities.

## ✨ Features

- **📁 Multi-Format Support** - CSV, Excel, PDF, Word, JSON, HTML, Parquet, and more
- **📊 20+ Chart Types** - Histograms, scatter plots, heatmaps, 3D charts, treemaps
- **⏱️ Time Series Analysis** - Trend detection, rolling statistics, seasonality
- **📥 Export Options** - Download charts as PNG, SVG, HTML, or hi-res images
- **🎨 Beautiful UI** - Dark theme with gradient accents and smooth animations

## 🚀 Quick Start

### 1. Activate Virtual Environment

```bash
# Windows
ag_env\Scripts\activate

# macOS/Linux
source ag_env/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Application

```bash
streamlit run app/main.py
```

The app will open in your browser at `http://localhost:8501`

## 📁 Supported File Formats

| Category | Formats |
|----------|---------|
| Spreadsheets | CSV, Excel (xlsx, xls), ODS, TSV |
| Documents | PDF tables, Word tables (docx) |
| Data | JSON, Parquet, Feather, HTML tables |
| Text | TXT (auto-detects delimiter) |

## 📊 Analysis Types

### Overview
- Data shape and memory usage
- Data quality score
- Column types detection
- Missing values analysis
- Correlation matrix

### Univariate
- Histogram
- Box Plot
- Violin Plot
- Bar Chart
- Pie Chart
- KDE Plot

### Bivariate
- Scatter Plot (with optional trendline)
- Line Chart
- Grouped Bar Chart
- Correlation Heatmap

### Multivariate
- Pair Plot
- 3D Scatter
- Parallel Coordinates
- Bubble Chart
- Treemap
- Sunburst

### Time Series
- Line with Range Slider
- Area Chart
- Rolling Statistics

## 📥 Export Options

- **PNG** - Standard resolution image
- **SVG** - Vector graphics for print
- **HTML** - Interactive chart
- **Hi-Res PNG** - High resolution for presentations

## 🛠️ Project Structure

```
day_27_anti_gravity/
├── ag_env/                 # Virtual environment
├── app/
│   ├── main.py             # Streamlit entry point
│   ├── config.py           # Configuration
│   ├── components/         # UI components
│   │   ├── sidebar.py
│   │   ├── data_preview.py
│   │   ├── statistics.py
│   │   └── export.py
│   └── modules/            # Core logic
│       ├── file_parser.py
│       ├── eda_engine.py
│       ├── time_series.py
│       └── viz_engine.py
├── assets/
│   └── styles.css          # Custom styling
├── requirements.txt
└── README.md
```

## 📝 Requirements

- Python 3.10+
- See `requirements.txt` for full dependencies

## ⚠️ Notes

- **PDF Parsing**: Requires Java Runtime Environment (JRE) for `tabula-py`
- **Large Datasets**: Files > 100MB may take longer to process
- **Image Export**: Requires `kaleido` package for PNG/SVG exports

## 📄 License

MIT License

---

Built with ❤️ using Streamlit and Plotly
