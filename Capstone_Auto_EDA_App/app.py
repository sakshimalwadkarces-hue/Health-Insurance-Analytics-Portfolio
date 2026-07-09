import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Enterprise App Configuration
st.set_page_config(page_title="Executive Data Engine", layout="wide", page_icon="📈")

# --- SIDEBAR: EXECUTIVE CONTROL PANEL ---
with st.sidebar:
    st.title("📈 Executive Controls")
    st.markdown("Upload a dataset to initialize the interactive engine.")
    uploaded_file = st.file_uploader("📤 Ingest CSV File:", type=["csv"])
    
    st.markdown("---")
    st.caption("© Chatake Innoworks Pvt. Ltd.")

# --- MAIN DASHBOARD AREA ---
st.title("Interactive Executive Analytics Dashboard")
st.markdown("Interact with the filters on the left to instantly query the dataset and update the metrics below.")

if uploaded_file is not None:
    try:
        # Ingest user file dynamically
        raw_df = pd.read_csv(uploaded_file)
        
        # --- DYNAMIC FILTERING ENGINE ---
        st.sidebar.markdown("### 🎛️ Dynamic Filters")
        
        # Auto-detect categorical columns for filtering (max 2 for clean UI)
        categorical_cols = raw_df.select_dtypes(include=['object', 'category']).columns.tolist()
        df = raw_df.copy()
        
        if len(categorical_cols) > 0:
            filter_col_1 = categorical_cols[0]
            selected_cats_1 = st.sidebar.multiselect(f"Filter by {filter_col_1}:", options=raw_df[filter_col_1].unique(), default=raw_df[filter_col_1].unique())
            df = df[df[filter_col_1].isin(selected_cats_1)]
            
        if len(categorical_cols) > 1:
            filter_col_2 = categorical_cols[1]
            selected_cats_2 = st.sidebar.multiselect(f"Filter by {filter_col_2}:", options=raw_df[filter_col_2].unique(), default=raw_df[filter_col_2].unique())
            df = df[df[filter_col_2].isin(selected_cats_2)]

        # --- EXECUTIVE KPI METRICS (Responds to Filters) ---
        st.markdown("### 📊 Live Operational Diagnostics")
        kpi1, kpi2, kpi3, kpi4 = st.columns(4)
        kpi1.metric(label="Filtered Records (Rows)", value=f"{df.shape[0]:,}", delta=f"{(df.shape[0]/raw_df.shape[0])*100:.1f}% of total")
        kpi2.metric(label="Total Features (Columns)", value=f"{df.shape[1]:,}")
        
        # If financial columns exist, show them; otherwise show missing data counts
        if 'Net_Sales' in df.columns:
            kpi3.metric(label="Total Net Sales", value=f"${df['Net_Sales'].sum():,.2f}")
        else:
            kpi3.metric(label="Total Missing Cells", value=f"{df.isna().sum().sum():,}")
            
        if 'Profit' in df.columns:
            kpi4.metric(label="Total Profit", value=f"${df['Profit'].sum():,.2f}")
        else:
            kpi4.metric(label="Duplicate Records", value=f"{df.duplicated().sum():,}")
            
        st.markdown("---")
        
        # --- INTERACTIVE TABS ---
        tab1, tab2, tab3 = st.tabs(["📋 Filtered Data View", "🔍 Statistical Summary", "📈 Interactive Visuals"])
        
        with tab1:
            st.subheader("Current Filtered Matrix")
            st.dataframe(df.head(50), use_container_width=True, hide_index=True)
            
        with tab2:
            st.subheader("Live Numerical Distribution")
            st.dataframe(df.describe().T, use_container_width=True)
            
        with tab3:
            st.subheader("Programmatic Visual Exploratory Analytics")
            numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
            
            if len(numeric_cols) >= 2:
                col1, col2 = st.columns(2)
                with col1:
                    target_var = st.selectbox("Select variable for distribution profiling:", numeric_cols)
                    fig, ax = plt.subplots(figsize=(6, 4))
                    sns.histplot(df[target_var], kde=True, color="royalblue", ax=ax)
                    ax.set_title(f"Distribution of {target_var}")
                    st.pyplot(fig)
                    
                with col2:
                    x_axis = st.selectbox("Select X-Axis Feature:", numeric_cols, index=0)
                    y_axis = st.selectbox("Select Y-Axis Feature:", numeric_cols, index=min(1, len(numeric_cols)-1))
                    fig3, ax3 = plt.subplots(figsize=(6, 4))
                    sns.scatterplot(data=df, x=x_axis, y=y_axis, alpha=0.6, color="coral", ax=ax3)
                    ax3.set_title(f"Bivariate Scatter: {x_axis} vs {y_axis}")
                    st.pyplot(fig3)
            else:
                st.warning("⚠️ Insufficient numeric features for visual rendering.")
                
    except Exception as e:
        st.error(f"❌ Error compiling automated profile pipeline: {e}")