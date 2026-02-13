"""
Universal EDA Application - Main Entry Point
A comprehensive exploratory data analysis tool built with Streamlit and Plotly.
"""

import streamlit as st
import pandas as pd
from pathlib import Path

# Import modules
import sys
import os

# Add project root to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.modules.file_parser import parse_file, get_supported_extensions
from app.modules.eda_engine import (
    get_column_info,
    get_descriptive_stats,
    get_missing_analysis,
    get_correlation_matrix,
    get_column_types_summary,
    get_data_quality_score,
    detect_outliers,
    get_categorical_stats,
)
from app.modules.time_series import (
    detect_datetime_columns,
    is_time_series,
    calculate_rolling_statistics,
    get_time_series_summary,
)
from app.modules.viz_engine import (
    create_histogram,
    create_box_plot,
    create_violin_plot,
    create_bar_chart,
    create_pie_chart,
    create_kde_plot,
    create_scatter_plot,
    create_line_chart,
    create_grouped_bar,
    create_heatmap,
    create_3d_scatter,
    create_parallel_coordinates,
    create_bubble_chart,
    create_sunburst,
    create_treemap,
    create_pair_plot,
    create_time_series_line,
    create_area_chart,
    create_rolling_stats_chart,
    create_missing_heatmap,
    create_missing_bar,
)
from app.components.data_preview import render_full_data_preview
from app.components.statistics import render_statistics_panel
from app.components.export import create_export_panel, create_data_export_panel
from app.config import APP_TITLE, APP_ICON, PLOTLY_THEMES


# Page configuration
st.set_page_config(
    page_title="Universal EDA",
    # developed_by="Mansoor Sarookh",
    page_icon=APP_ICON,
    layout="wide",
    initial_sidebar_state="expanded",
)


# Load custom CSS
def load_css():
    css_path = Path(__file__).parent.parent / "assets" / "styles.css"
    if css_path.exists():
        with open(css_path) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


load_css()


# Initialize session state
if 'df' not in st.session_state:
    st.session_state.df = None
if 'file_name' not in st.session_state:
    st.session_state.file_name = None


def main():
    # Header
    st.title(APP_TITLE)
    # st.subheader("Universal EDA")
    st.subheader("Developed by Mansoor Sarookh")
    st.markdown("*Explore any dataset with interactive visualizations and extract business, educational, and research insights.*")
    
    # Sidebar
    with st.sidebar:
        st.header("📁 Upload Data")
        
        uploaded_file = st.file_uploader(
            "Choose a file",
            type=get_supported_extensions(),
            help="Supported: CSV, Excel, PDF, Word, JSON, HTML, Parquet, etc.",
        )
        
        if uploaded_file:
            try:
                df, status = parse_file(uploaded_file)
                st.session_state.df = df
                st.session_state.file_name = uploaded_file.name
                st.success(status)
            except Exception as e:
                st.error(f"Error: {str(e)}")
                st.session_state.df = None
        
        st.divider()
        
        # Analysis type
        st.header("📊 Analysis Type")
        analysis_type = st.radio(
            "Select:",
            ['Overview', 'Univariate', 'Bivariate', 'Multivariate', 'Time Series'],
        )
        
        st.divider()
        
        # Theme
        st.header("🎨 Theme")
        theme = st.selectbox("Chart theme:", PLOTLY_THEMES, index=2)
    
    # Main content
    df = st.session_state.df
    
    if df is None:
        # Welcome screen
        st.markdown("""
        ## 👋 Welcome!
        
        Upload a dataset to get started with exploratory data analysis.
        
        ### Supported Formats
        
        | Category | Formats |
        |----------|---------|
        | **Spreadsheets** | CSV, Excel (xlsx, xls), ODS, TSV |
        | **Documents** | PDF tables, Word tables |
        | **Data** | JSON, Parquet, Feather, HTML tables |
        
        ### Features
        
        - 📊 **Automatic Analysis** - Data types, statistics, quality scores
        - 📈 **20+ Chart Types** - Histograms, scatter plots, heatmaps, 3D charts
        - ⏱️ **Time Series** - Trend analysis, rolling stats, seasonality
        - 📥 **Export** - Download charts as PNG, SVG, HTML, or animated GIF
        """)
        return
    
    # Get column type information
    column_types = get_column_types_summary(df)
    numeric_cols = column_types.get('numeric', [])
    categorical_cols = column_types.get('categorical', [])
    datetime_cols = detect_datetime_columns(df)
    
    # Overview tab
    if analysis_type == 'Overview':
        st.header("📋 Dataset Overview")
        
        # Full data preview
        column_info = get_column_info(df)
        quality_score = get_data_quality_score(df)
        
        render_full_data_preview(df, column_info, quality_score, column_types)
        
        st.divider()
        
        # Statistics panel
        st.header("📈 Statistics")
        descriptive_stats = get_descriptive_stats(df)
        missing_df = get_missing_analysis(df)
        correlation = get_correlation_matrix(df)
        outliers = detect_outliers(df)
        categorical_stats = get_categorical_stats(df)
        
        render_statistics_panel(
            descriptive_stats,
            missing_df,
            correlation,
            outliers,
            categorical_stats
        )
        
        # Correlation heatmap
        if not correlation.empty:
            st.divider()
            st.header("🔗 Correlation Matrix")
            fig = create_heatmap(correlation, theme=theme)
            st.plotly_chart(fig, use_container_width=True)
            create_export_panel(fig, 'correlation_heatmap', 'overview_corr')
        
        # Missing values visualization
        if missing_df['Missing Count'].sum() > 0:
            st.divider()
            st.header("❓ Missing Values Visualization")
            
            col1, col2 = st.columns(2)
            
            with col1:
                fig_bar = create_missing_bar(missing_df, theme=theme)
                st.plotly_chart(fig_bar, use_container_width=True)
            
            with col2:
                fig_heat = create_missing_heatmap(df, theme=theme)
                st.plotly_chart(fig_heat, use_container_width=True)
        
        # Data export
        st.divider()
        create_data_export_panel(df, st.session_state.file_name or 'data', 'overview_data')
    
    # Univariate analysis
    elif analysis_type == 'Univariate':
        st.header("📊 Univariate Analysis")
        
        all_cols = numeric_cols + categorical_cols
        
        if not all_cols:
            st.warning("No suitable columns found for univariate analysis.")
            return
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            selected_col = st.selectbox("Select column:", all_cols)
        
        with col2:
            chart_type = st.selectbox(
                "Chart type:",
                ['Histogram', 'Box Plot', 'Violin Plot', 'Bar Chart', 'Pie Chart', 'KDE Plot']
            )
        
        # Chart options
        with st.expander("⚙️ Chart Options"):
            bins = st.slider("Histogram bins:", 10, 100, 30)
            top_n = st.slider("Top N categories:", 5, 50, 15)
        
        # Generate chart
        is_numeric = selected_col in numeric_cols
        
        if chart_type == 'Histogram' and is_numeric:
            fig = create_histogram(df, selected_col, bins=bins, theme=theme)
        elif chart_type == 'Box Plot' and is_numeric:
            fig = create_box_plot(df, selected_col, theme=theme)
        elif chart_type == 'Violin Plot' and is_numeric:
            fig = create_violin_plot(df, selected_col, theme=theme)
        elif chart_type == 'Bar Chart':
            fig = create_bar_chart(df, selected_col, top_n=top_n, theme=theme)
        elif chart_type == 'Pie Chart':
            fig = create_pie_chart(df, selected_col, top_n=top_n, theme=theme)
        elif chart_type == 'KDE Plot' and is_numeric:
            fig = create_kde_plot(df, selected_col, theme=theme)
        else:
            st.warning(f"{chart_type} requires {'numeric' if not is_numeric else 'categorical'} data.")
            fig = create_bar_chart(df, selected_col, top_n=top_n, theme=theme)
        
        st.plotly_chart(fig, use_container_width=True)
        create_export_panel(fig, f'univariate_{selected_col}', 'uni')
    
    # Bivariate analysis
    elif analysis_type == 'Bivariate':
        st.header("📈 Bivariate Analysis")
        
        if len(df.columns) < 2:
            st.warning("Need at least 2 columns for bivariate analysis.")
            return
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            x_col = st.selectbox("X-axis:", df.columns.tolist())
        
        with col2:
            y_col = st.selectbox("Y-axis:", df.columns.tolist(), index=min(1, len(df.columns)-1))
        
        with col3:
            chart_type = st.selectbox(
                "Chart type:",
                ['Scatter Plot', 'Line Chart', 'Grouped Bar', 'Heatmap']
            )
        
        # Additional options
        with st.expander("⚙️ Options"):
            color_col = st.selectbox(
                "Color by (optional):",
                ['None'] + categorical_cols
            )
            color_col = None if color_col == 'None' else color_col
            
            add_trendline = st.checkbox("Add trendline") if chart_type == 'Scatter Plot' else False
        
        # Generate chart
        if chart_type == 'Scatter Plot':
            fig = create_scatter_plot(
                df, x_col, y_col,
                color_col=color_col,
                trendline='ols' if add_trendline else None,
                theme=theme
            )
        elif chart_type == 'Line Chart':
            fig = create_line_chart(df, x_col, y_col, color_col=color_col, theme=theme)
        elif chart_type == 'Grouped Bar':
            if color_col:
                fig = create_grouped_bar(df, x_col, y_col, color_col, theme=theme)
            else:
                st.info("Please select a 'Color by' column for grouped bar chart.")
                fig = create_scatter_plot(df, x_col, y_col, theme=theme)
        elif chart_type == 'Heatmap':
            correlation = get_correlation_matrix(df)
            fig = create_heatmap(correlation, theme=theme)
        else:
            fig = create_scatter_plot(df, x_col, y_col, theme=theme)
        
        st.plotly_chart(fig, use_container_width=True)
        create_export_panel(fig, f'bivariate_{x_col}_{y_col}', 'bi')
    
    # Multivariate analysis
    elif analysis_type == 'Multivariate':
        st.header("🔮 Multivariate Analysis")
        
        if len(numeric_cols) < 2:
            st.warning("Need at least 2 numeric columns for multivariate analysis.")
            return
        
        chart_type = st.selectbox(
            "Chart type:",
            ['Pair Plot', '3D Scatter', 'Parallel Coordinates', 'Bubble Chart', 'Treemap', 'Sunburst']
        )
        
        if chart_type in ['Pair Plot', 'Parallel Coordinates']:
            selected_cols = st.multiselect(
                "Select columns (2-5):",
                numeric_cols,
                default=numeric_cols[:min(3, len(numeric_cols))],
                max_selections=5
            )
            
            if len(selected_cols) < 2:
                st.warning("Please select at least 2 columns.")
                return
            
            color_col = st.selectbox("Color by (optional):", ['None'] + categorical_cols)
            color_col = None if color_col == 'None' else color_col
            
            if chart_type == 'Pair Plot':
                fig = create_pair_plot(df, selected_cols, color_col=color_col, theme=theme)
            else:
                fig = create_parallel_coordinates(df, selected_cols, color_col=color_col, theme=theme)
        
        elif chart_type == '3D Scatter':
            if len(numeric_cols) < 3:
                st.warning("Need at least 3 numeric columns for 3D scatter.")
                return
            
            col1, col2, col3 = st.columns(3)
            with col1:
                x_col = st.selectbox("X:", numeric_cols)
            with col2:
                y_col = st.selectbox("Y:", numeric_cols, index=min(1, len(numeric_cols)-1))
            with col3:
                z_col = st.selectbox("Z:", numeric_cols, index=min(2, len(numeric_cols)-1))
            
            color_col = st.selectbox("Color by:", ['None'] + categorical_cols)
            color_col = None if color_col == 'None' else color_col
            
            fig = create_3d_scatter(df, x_col, y_col, z_col, color_col=color_col, theme=theme)
        
        elif chart_type == 'Bubble Chart':
            col1, col2, col3 = st.columns(3)
            with col1:
                x_col = st.selectbox("X:", numeric_cols)
            with col2:
                y_col = st.selectbox("Y:", numeric_cols, index=min(1, len(numeric_cols)-1))
            with col3:
                size_col = st.selectbox("Size:", numeric_cols, index=min(2, len(numeric_cols)-1))
            
            color_col = st.selectbox("Color by:", ['None'] + categorical_cols)
            color_col = None if color_col == 'None' else color_col
            
            fig = create_bubble_chart(df, x_col, y_col, size_col, color_col=color_col, theme=theme)
        
        elif chart_type in ['Treemap', 'Sunburst']:
            if len(categorical_cols) < 1:
                st.warning("Need categorical columns for hierarchical charts.")
                return
            
            path_cols = st.multiselect(
                "Hierarchy path (order matters):",
                categorical_cols,
                default=[categorical_cols[0]] if categorical_cols else []
            )
            
            value_col = st.selectbox("Values (optional):", ['Count'] + numeric_cols)
            
            if not path_cols:
                st.warning("Please select at least one column for the hierarchy.")
                return
            
            # Prepare data for hierarchical chart
            if value_col == 'Count':
                plot_df = df.groupby(path_cols).size().reset_index(name='Count')
                value_col = 'Count'
            else:
                plot_df = df.groupby(path_cols)[value_col].sum().reset_index()
            
            if chart_type == 'Treemap':
                fig = create_treemap(plot_df, path_cols, values=value_col, theme=theme)
            else:
                fig = create_sunburst(plot_df, path_cols, values=value_col, theme=theme)
        else:
            st.warning("Select a valid chart type.")
            return
        
        st.plotly_chart(fig, use_container_width=True)
        create_export_panel(fig, f'multivariate_{chart_type.lower().replace(" ", "_")}', 'multi')
    
    # Time Series analysis
    elif analysis_type == 'Time Series':
        st.header("⏱️ Time Series Analysis")
        
        # Detect or select datetime column
        if datetime_cols:
            datetime_col = st.selectbox("DateTime column:", datetime_cols)
        else:
            datetime_col = st.selectbox(
                "DateTime column (will attempt parsing):",
                df.columns.tolist()
            )
            st.info("No datetime columns detected. Will attempt to parse selected column.")
        
        if not numeric_cols:
            st.warning("Need numeric columns for time series analysis.")
            return
        
        value_col = st.selectbox("Value column:", numeric_cols)
        
        # Check if valid time series
        ts_info = is_time_series(df, datetime_col)
        
        if ts_info.get('is_time_series'):
            st.success(f"✅ Valid time series detected! Frequency: {ts_info.get('frequency', 'irregular')}")
            
            with st.expander("📊 Time Series Info"):
                st.json(ts_info)
        else:
            st.warning(f"⚠️ May not be a proper time series: {ts_info.get('reason', 'Unknown')}")
        
        # Chart options
        chart_type = st.selectbox(
            "Chart type:",
            ['Line with Range Slider', 'Area Chart', 'Rolling Statistics']
        )
        
        with st.expander("⚙️ Options"):
            add_range_slider = st.checkbox("Add range slider", value=True)
            rolling_window = st.slider("Rolling window:", 2, 30, 7)
        
        # Prepare data
        try:
            plot_df = df.copy()
            if not pd.api.types.is_datetime64_any_dtype(plot_df[datetime_col]):
                plot_df[datetime_col] = pd.to_datetime(plot_df[datetime_col])
            plot_df = plot_df.sort_values(datetime_col)
        except Exception as e:
            st.error(f"Error parsing datetime: {e}")
            return
        
        # Generate chart
        if chart_type == 'Line with Range Slider':
            fig = create_time_series_line(
                plot_df, datetime_col, value_col,
                add_range_slider=add_range_slider,
                theme=theme
            )
        
        elif chart_type == 'Area Chart':
            fig = create_area_chart(plot_df, datetime_col, value_col, theme=theme)
        
        elif chart_type == 'Rolling Statistics':
            # Calculate rolling stats
            from app.modules.time_series import calculate_rolling_statistics
            
            rolling_df = calculate_rolling_statistics(
                plot_df, datetime_col, value_col,
                windows=[rolling_window]
            )
            
            fig = create_rolling_stats_chart(
                rolling_df,
                datetime_col,
                'Value',
                f'Rolling_Mean_{rolling_window}',
                f'Rolling_Std_{rolling_window}',
                theme=theme
            )
        else:
            fig = create_time_series_line(plot_df, datetime_col, value_col, theme=theme)
        
        st.plotly_chart(fig, use_container_width=True)
        create_export_panel(fig, f'timeseries_{value_col}', 'ts')
        
        # Time series summary
        st.divider()
        st.subheader("📈 Time Series Summary")
        
        ts_summary = get_time_series_summary(plot_df, datetime_col, value_col)
        
        if 'error' not in ts_summary:
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("**Trend:**", ts_summary.get('trend', {}).get('trend', 'N/A'))
                
            with col2:
                seasonality = ts_summary.get('seasonality', {})
                patterns = [k for k, v in seasonality.items() if v]
                st.write("**Detected Patterns:**", ', '.join(patterns) if patterns else 'None')


# import streamlit as st

# footer_html = """
# <style>
# .footer {
#     position: fixed;
#     left: 0;
#     bottom: 0;
#     width: 100%;
#     # background-color: #f0f2f6; /* Light gray */
#     # color: #333;
#     # color: black;
#     # color: rgb(14, 17, 23);
#     text-align: center;
#     padding: 10px;
#     font-size: 14px;
# }
# .footer a {
#     color: #007BFF;
#     text-decoration: none;
# }
# </style>
# <div class="footer">
#     <p>Developed with ❤️ by <a href="https://mansoorsarookh.com" target="_blank">Mansoor Sarookh</a> | <a href="/privacy">Privacy Policy</a></p>
# </div>
# """ 
# st.markdown(footer_html, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
