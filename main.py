import streamlit as st

from data_preparation import LOCAL_CSV, prepare_data
from visualizations import create_visualizations


def main():
    st.set_page_config(page_title="AI Model Analysis", layout="wide")
    st.title("AI Model Analysis")
    if LOCAL_CSV.is_file():
        st.caption("Local CSV · Charts and exported files contain your own data.")
    else:
        st.caption("Synthetic demo · All model names, scores, speeds and prices are fictional.")
    data = prepare_data()
    if data.empty:
        st.error("No models have complete scores, positive prices and positive throughput.")
        return

    charts = create_visualizations(data)
    tabs = st.tabs(["Speed Analysis", "Cost Analysis", "Model Rankings"])
    for tab, chart in zip(tabs, charts):
        with tab:
            st.altair_chart(chart, theme="streamlit", width="stretch")


if __name__ == "__main__":
    main()
