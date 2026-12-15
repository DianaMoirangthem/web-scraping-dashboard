import streamlit as st
import pandas as pd
import plotly.express as px
from scraper import scrape_website, load_sample_data

st.set_page_config(page_title="WebScope | Scraping Analytics", page_icon="◈", layout="wide")

# ---- Theme helpers ----
st.markdown("""
<style>
:root { color-scheme: dark; }
.stApp { background: #0b0d10; color: #e5e7eb; }
[data-testid="stSidebar"] { background: #11151a; border-right: 1px solid #252b33; }
.block-container { padding-top: 1.8rem; padding-bottom: 2rem; max-width: 1500px; }
h1,h2,h3 { color: #f3f4f6 !important; }
p, label, span { color: #c4c9d1; }
div[data-testid="stMetric"] {
    background: linear-gradient(145deg,#171c22,#11151a);
    border: 1px solid #2b323c; padding: 16px 18px; border-radius: 13px;
}
div[data-testid="stMetricLabel"] { color: #9ca3af; }
div[data-testid="stMetricValue"] { color: #f9fafb; }
.stButton > button, .stDownloadButton > button {
    background: #d1d5db; color: #111827; border: 0; border-radius: 8px;
    font-weight: 650; min-height: 2.6rem;
}
.stButton > button:hover, .stDownloadButton > button:hover {
    background: #f3f4f6; color: #000;
}
div[data-testid="stDataFrame"] { border: 1px solid #2b323c; border-radius: 10px; }
section[data-testid="stMain"] { background: #0b0d10; }
.hero {
    background: linear-gradient(110deg,#1c222a,#11151a);
    border: 1px solid #303844; border-radius: 16px; padding: 24px 26px; margin-bottom: 22px;
}
.eyebrow { color:#9ca3af; text-transform:uppercase; letter-spacing:2px; font-size:11px; font-weight:700; }
.muted { color:#9ca3af; }
</style>
""", unsafe_allow_html=True)

if "scraped_data" not in st.session_state:
    st.session_state.scraped_data = None
if "scrape_info" not in st.session_state:
    st.session_state.scrape_info = {}

with st.sidebar:
    st.markdown("## ◈ WebScope")
    st.caption("SCRAPING & ANALYTICS")
    page = st.radio("NAVIGATION", ["Overview", "Scrape a website", "Dataset explorer", "About project"])
    st.divider()
    st.caption("Built with Python · BeautifulSoup · Streamlit")
    st.caption("Use only public pages you are permitted to access.")

if page == "Overview":
    st.markdown("""
    <div class="hero">
      <div class="eyebrow">WEB DATA INTELLIGENCE PLATFORM</div>
      <h1 style="margin:8px 0 5px 0;">WebScope Dashboard</h1>
      <p style="margin:0;color:#aeb6c2;">Collect, inspect and understand publicly available web data — all in one workspace.</p>
    </div>
    """, unsafe_allow_html=True)
    data = st.session_state.scraped_data
    if data is None:
        st.info("No live scrape loaded yet. Open **Scrape a website** or load the sample dataset below.")
        if st.button("Load sample dataset"):
            st.session_state.scraped_data = load_sample_data()
            st.session_state.scrape_info = {"url": "Built-in sample dataset", "status": "Sample data"}
            st.rerun()
        data = load_sample_data()
    else:
        st.caption(f"Current source: {st.session_state.scrape_info.get('url', 'Unknown')}")
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Records", f"{len(data):,}")
    c2.metric("Headings", int((data["type"] == "Heading").sum()) if "type" in data else 0)
    c3.metric("Links", int((data["type"] == "Link").sum()) if "type" in data else 0)
    c4.metric("Paragraphs", int((data["type"] == "Paragraph").sum()) if "type" in data else 0)
    left,right = st.columns([1.25,1])
    with left:
        st.subheader("Extracted content")
        st.dataframe(data.head(12), use_container_width=True, hide_index=True)
    with right:
        st.subheader("Content distribution")
        if "type" in data and not data.empty:
            counts = data["type"].value_counts().rename_axis("Content type").reset_index(name="Count")
            fig = px.pie(counts, names="Content type", values="Count", hole=.62,
                         color_discrete_sequence=["#d1d5db","#8b949e","#59636f","#343d48","#aeb6c2"])
            fig.update_layout(paper_bgcolor="#0b0d10", plot_bgcolor="#0b0d10",
                              font_color="#e5e7eb", margin=dict(t=10,b=10,l=10,r=10),
                              legend=dict(font=dict(color="#c4c9d1")))
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.caption("No chart data available.")
    st.markdown("### Workflow")
    w1,w2,w3 = st.columns(3)
    w1.markdown("**01 · Connect**  \nEnter a public webpage URL.")
    w2.markdown("**02 · Extract**  \nParse headings, links, paragraphs and tables.")
    w3.markdown("**03 · Analyze**  \nExplore results and export CSV datasets.")

elif page == "Scrape a website":
    st.title("Scrape a website")
    st.write("Extract visible page content from a public webpage.")
    with st.form("scrape_form"):
        url = st.text_input("Website URL", placeholder="https://example.com")
        max_items = st.slider("Maximum extracted items", min_value=25, max_value=500, value=200, step=25)
        include_tables = st.checkbox("Extract HTML tables", value=True)
        submitted = st.form_submit_button("Start scraping")
    if submitted:
        if not url.strip():
            st.error("Please enter a website URL.")
        else:
            with st.spinner("Fetching and parsing the webpage..."):
                try:
                    result, info = scrape_website(url.strip(), max_items=max_items, include_tables=include_tables)
                    st.session_state.scraped_data = result
                    st.session_state.scrape_info = info
                    st.success(f"Scraping completed. Extracted {len(result)} items.")
                except Exception as exc:
                    st.error(str(exc))
    if st.session_state.scraped_data is not None:
        st.markdown("### Latest scrape")
        st.caption(f"Source: {st.session_state.scrape_info.get('url','')}")
        st.dataframe(st.session_state.scraped_data, use_container_width=True, hide_index=True)
        csv = st.session_state.scraped_data.to_csv(index=False).encode("utf-8-sig")
        st.download_button("Download scraped dataset (CSV)", csv, "webscope_scraped_data.csv", "text/csv")

elif page == "Dataset explorer":
    st.title("Dataset explorer")
    st.write("Upload your own CSV file or explore data collected with WebScope.")

    uploaded_file = st.file_uploader("Upload a CSV dataset", type=["csv"], help="Choose a .csv file from your computer.")
    if uploaded_file is not None:
        try:
            uploaded_data = pd.read_csv(uploaded_file)
            st.session_state.scraped_data = uploaded_data
            st.session_state.scrape_info = {"url": f"Uploaded file: {uploaded_file.name}"}
            st.success(f"Loaded {len(uploaded_data):,} rows and {len(uploaded_data.columns)} columns from {uploaded_file.name}.")
        except Exception as exc:
            st.error(f"Could not read this CSV file: {exc}")

    data = st.session_state.scraped_data
    if data is None:
        st.info("No dataset loaded yet. Upload a CSV, load sample data, or scrape a website first.")
        if st.button("Load sample dataset"):
            st.session_state.scraped_data = load_sample_data()
            st.session_state.scrape_info = {"url":"Built-in sample dataset"}
            st.rerun()
    else:
        st.caption(f"{len(data)} rows · {len(data.columns)} columns")
        types = ["All"] + sorted(data["type"].dropna().unique().tolist()) if "type" in data else ["All"]
        selected = st.selectbox("Filter by content type", types)
        view = data if selected == "All" or "type" not in data else data[data["type"] == selected]
        search = st.text_input("Search extracted text")
        if search:
            mask = view.astype(str).apply(lambda col: col.str.contains(search, case=False, na=False)).any(axis=1)
            view = view[mask]
        st.dataframe(view, use_container_width=True, hide_index=True)
        st.download_button("Export filtered CSV", view.to_csv(index=False).encode("utf-8-sig"),
                           "webscope_filtered_data.csv", "text/csv")
        if "type" in view and not view.empty:
            st.subheader("Records by type")
            chart_data = view["type"].value_counts().rename_axis("Type").reset_index(name="Records")
            fig = px.bar(chart_data, x="Type", y="Records", text="Records",
                         color="Type", color_discrete_sequence=["#d1d5db","#8b949e","#59636f","#343d48"])
            fig.update_layout(paper_bgcolor="#0b0d10", plot_bgcolor="#0b0d10", font_color="#e5e7eb",
                              showlegend=False, margin=dict(t=20,b=20,l=10,r=10))
            st.plotly_chart(fig, use_container_width=True)

else:
    st.title("About WebScope")
    st.markdown("""
    **WebScope** is a portfolio-ready web scraping and analytics project.

    **Technology stack**
    - Python for application logic
    - Requests for HTTP requests
    - BeautifulSoup for HTML parsing
    - Pandas for dataset preparation
    - Plotly for interactive charts
    - Streamlit for the web dashboard

    **Data collected**
    - Page title and metadata
    - Headings (H1–H6)
    - Paragraph text
    - Hyperlinks and their destinations
    - HTML tables (when present)

    **Responsible scraping**
    - Scrape only public pages you are authorized to access.
    - Review the website's Terms of Service and robots.txt.
    - Respect rate limits; do not bypass logins, CAPTCHAs, paywalls or access controls.
    - This starter project makes one page request per scrape and does not crawl a site.
    """)
    st.warning("Websites can change their HTML structure or block automated requests. Always validate extracted data before using it.")
