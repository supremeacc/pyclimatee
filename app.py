import streamlit as st

from components.sidebar import render_sidebar
from components.heatmap_panel import render_heatmap_panel
from components.timeseries_panel import render_timeseries_panel
from components.comparison_panel import render_comparison_panel
from components.insights_panel import render_insights_panel
from components.story_panel import render_story_panel
from modules.visualizations import generate_climate_animation

# ── Page Config ──
st.set_page_config(
    page_title="PyClimaExplorer",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Dark‑Theme Custom CSS ──
st.markdown("""
<style>
    /* ---- Global overrides ---- */
    [data-testid="stAppViewContainer"] {
        background-color: #0f172a;
        color: #e2e8f0;
    }
    [data-testid="stSidebar"] {
        background-color: #1e293b;
        border-right: 1px solid #334155;
    }
    
    /* Section card wrapper */
    .section-card {
        background: #1e293b;
        border: 1px solid #334155;
        border-radius: 12px;
        padding: 1.5rem 1.8rem;
        margin-bottom: 1.6rem;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.3), 0 2px 4px -2px rgba(0, 0, 0, 0.3);
    }
    
    /* Global Text Classes */
    h1, h2, h3, h4, .section-header {
        color: #e2e8f0 !important;
    }
    
    p, span, div {
        color: #cbd5e1;
    }
    
    /* Section headers */
    .section-header {
        font-size: 1.25rem;
        font-weight: 600;
        margin-bottom: 0.5rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    .section-desc {
        font-size: 0.9rem;
        color: #94a3b8;
        margin-bottom: 1rem;
    }
    
    /* Subtle dividers */
    hr {
        border: none;
        border-top: 1px solid #334155;
        margin: 1.5rem 0;
    }
    
    /* Tab styling tweaks */
    [data-testid="stTabs"] button {
        color: #94a3b8 !important;
        font-weight: 500;
    }
    [data-testid="stTabs"] button[aria-selected="true"] {
        color: #38bdf8 !important;
        border-bottom-color: #38bdf8 !important;
    }
</style>
""", unsafe_allow_html=True)

# ── Hero Header ──
st.title("PYCLIMAEXPLORER")
st.subheader("Climate Intelligence Dashboard")
st.markdown("---")

# ── Session State ──
if 'dataset' not in st.session_state:
    st.session_state.dataset = None

# ── Sidebar Controls ──
selected_var, selected_time, lat, lon = render_sidebar()

# ── Main Content ──
if st.session_state.dataset is not None and selected_var is not None:
    ds = st.session_state.dataset

    # ── Row 1: Global Climate Map ──
    with st.container():
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        render_heatmap_panel(ds, selected_var, selected_time, lat, lon)
        st.markdown('</div>', unsafe_allow_html=True)

    # ── Row 2: Time Series and Insights ──
    col1, col2 = st.columns([2, 1])
    with col1:
        with st.container():
            st.markdown('<div class="section-card">', unsafe_allow_html=True)
            render_timeseries_panel(ds, selected_var, lat, lon)
            st.markdown('</div>', unsafe_allow_html=True)
            
    with col2:
        with st.container():
            st.markdown('<div class="section-card">', unsafe_allow_html=True)
            render_insights_panel(ds, selected_var)
            st.markdown('</div>', unsafe_allow_html=True)

    # ── Row 3: Comparison Mode ──
    with st.container():
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        render_comparison_panel(ds, selected_var)
        st.markdown('</div>', unsafe_allow_html=True)

    # ── Row 4: Climate Animation ──
    with st.container():
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        st.markdown('<div class="section-header"><span class="icon">⏳</span> Climate Animation</div>', unsafe_allow_html=True)
        st.caption("Animated playback of the dataset over all available time slices.")
        if st.button("▶ Generate Animation", key="anim_btn"):
            with st.spinner("Generating animation frames…"):
                fig_anim = generate_climate_animation(ds, selected_var)
                if fig_anim:
                    st.plotly_chart(fig_anim, use_container_width=True, config={"displaylogo": False, "scrollZoom": True, "responsive": True})
        st.markdown('</div>', unsafe_allow_html=True)

    # ── Footer: Dataset Metadata ──
    with st.expander("📄 Dataset Metadata"):
        st.code(str(ds), language=None)

else:
    # Empty state
    st.markdown("""
    <div style="text-align: center; padding: 6rem 2rem;">
        <p style="font-size: 3rem; margin-bottom: 0.5rem;">🌐</p>
        <h3 style="color: #8b949e; font-weight: 400;">No dataset loaded</h3>
        <p style="color: #484f58;">Upload a <code>.nc</code> file in the sidebar to start exploring climate data.</p>
    </div>
    """, unsafe_allow_html=True)
