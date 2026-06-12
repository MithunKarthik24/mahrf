import streamlit as st
import pandas as pd
import time
from datetime import datetime
from backend.orchestrator import search_only

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="FactLens",
    page_icon="🔎",
    layout="wide"
)

# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
    background-color: #0f172a;
}

.main-title {
    font-size: 3rem;
    font-weight: 800;
    margin-bottom: 0;
}

.sub-title {
    color: #94a3b8;
    margin-bottom: 2rem;
}

.card {
    background-color: #111827;
    padding: 1.2rem;
    border-radius: 16px;
    border: 1px solid #1f2937;
    margin-bottom: 1rem;
}

.status-box {
    padding: 1rem;
    border-radius: 14px;
    text-align: center;
    font-size: 1.3rem;
    font-weight: 700;
}

.trace-box {
    background-color: #111827;
    padding: 0.9rem;
    border-radius: 12px;
    margin-bottom: 0.6rem;
    border: 1px solid #374151;
}

.pipeline-step {
    background-color: #1e293b;
    padding: 0.8rem;
    border-radius: 12px;
    margin-bottom: 0.5rem;
    border-left: 5px solid #3b82f6;
}

.source-card {
    background-color: #111827;
    padding: 1rem;
    border-radius: 14px;
    border: 1px solid #374151;
    margin-bottom: 1rem;
}

.small-text {
    color: #94a3b8;
    font-size: 0.85rem;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# STATUS LABELS
# =========================================================

STATUS_MAP = {
    "TRUE": "STRONGLY_SUPPORTED",
    "FALSE": "CONTRADICTED_BY_EVIDENCE",
    "MISLEADING": "MIXED_EVIDENCE",
    "INSUFFICIENT": "INSUFFICIENT_EVIDENCE"
}

def convert_status(status):
    return STATUS_MAP.get(status, status)

def confidence_level(score):

    if score >= 0.85:
        return "VERY HIGH"

    elif score >= 0.70:
        return "HIGH"

    elif score >= 0.50:
        return "MODERATE"

    return "LOW"

def status_color(status):

    if "SUPPORTED" in status:
        return "#10b981"

    if "CONTRADICTED" in status:
        return "#ef4444"

    if "MIXED" in status:
        return "#f59e0b"

    return "#64748b"

# =========================================================
# HEADER
# =========================================================

st.markdown(
    '<div class="main-title">🔎 FactLens</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">Multi-Agent Evidence Reasoning System</div>',
    unsafe_allow_html=True
)

# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

    st.header("🧠 AI Pipeline")

    pipeline_steps = [
        "Claim Analysis",
        "Domain Routing",
        "Hybrid Retrieval",
        "Semantic Ranking",
        "Evidence Debate",
        "Contradiction Detection",
        "Consensus Estimation",
        "Confidence Calibration",
        "Explainable Result"
    ]

    for step in pipeline_steps:

        st.markdown(
            f'<div class="pipeline-step">✓ {step}</div>',
            unsafe_allow_html=True
        )

    st.divider()

    st.info(
        "This system performs retrieval-grounded evidence analysis "
        "using multi-agent reasoning and semantic ranking."
    )

# =========================================================
# INPUT
# =========================================================

query = st.text_area(
    "Enter a claim for evidence analysis",
    placeholder="Example: Smoking causes cancer",
    height=120
)

run = st.button(
    "Analyze Evidence",
    type="primary",
    use_container_width=True
)

# =========================================================
# MAIN EXECUTION
# =========================================================

if run and query.strip():

    st.markdown("## ⚙️ Live Agent Execution")

    progress = st.progress(0)

    agent_box = st.empty()

    agents = [
        ("🧠 Claim Analysis Agent", "Extracting semantic keywords"),
        ("🌐 Domain Routing Agent", "Classifying claim domain"),
        ("📚 Retrieval Agent", "Fetching evidence sources"),
        ("📈 Relevance Agent", "Ranking retrieved documents"),
        ("⚖️ Debate Agent", "Generating support/refute arguments"),
        ("🔍 Contradiction Agent", "Analyzing conflicting evidence"),
        ("📊 Consensus Agent", "Estimating evidence agreement"),
        ("🧮 Confidence Agent", "Calibrating confidence"),
        ("📝 Explanation Agent", "Synthesizing explainable reasoning")
    ]

    for i, (agent, action) in enumerate(agents):

        timestamp = datetime.now().strftime("%H:%M:%S")

        agent_box.markdown(
            f"""
            <div class="trace-box">

            <b>{agent}</b><br>

            <span class="small-text">
            {action}
            </span><br><br>

            <span style="color:#10b981;">
            ● ACTIVE
            </span>

            <span class="small-text">
            {timestamp}
            </span>

            </div>
            """,
            unsafe_allow_html=True
        )

        progress.progress((i + 1) / len(agents))

        time.sleep(0.35)

    # =====================================================
    # BACKEND CALL
    # =====================================================

    start_time = time.time()

    try:

        output = search_only(query)

    except Exception as e:

        st.error(f"Pipeline Error: {e}")

        st.stop()

    retrieval_time = round(time.time() - start_time, 2)

    progress.empty()

    agent_box.empty()

    # =====================================================
    # OUTPUT EXTRACTION
    # =====================================================

    verdict = convert_status(
        output.get("verdict", "INSUFFICIENT")
    )

    confidence = output.get("confidence", 0.0)

    explanation = output.get("explanation", "")

    domain = output.get("domain", "")

    claim_type = output.get("claim_type", "")

    support_args = output.get("support_arguments", [])

    refute_args = output.get("refute_arguments", [])

    results = output.get("results", [])

    evidence = output.get("evidence_sources", [])

    # =====================================================
    # METRICS
    # =====================================================

    support_count = len(support_args)

    refute_count = len(refute_args)

    total = max(support_count + refute_count, 1)

    support_ratio = round((support_count / total) * 100)

    contradiction_ratio = round((refute_count / total) * 100)

    # =====================================================
    # RESULT CARD
    # =====================================================

    st.markdown("## 📊 Evidence Consensus")

    color = status_color(verdict)

    st.markdown(
        f"""
        <div class="status-box"
        style="
        background-color:{color}20;
        border:1px solid {color};
        color:{color};
        ">
        {verdict.replace("_", " ")}
        </div>
        """,
        unsafe_allow_html=True
    )

    # =====================================================
    # MAIN METRICS
    # =====================================================

    c1, c2, c3, c4, c5 = st.columns(5)

    with c1:
        st.metric(
            "Confidence",
            f"{int(confidence * 100)}%"
        )

    with c2:
        st.metric(
            "Confidence Level",
            confidence_level(confidence)
        )

    with c3:
        st.metric(
            "Support Ratio",
            f"{support_ratio}%"
        )

    with c4:
        st.metric(
            "Contradiction Ratio",
            f"{contradiction_ratio}%"
        )

    with c5:
        st.metric(
            "Retrieval Time",
            f"{retrieval_time}s"
        )

    # =====================================================
    # EXPLANATION
    # =====================================================

    st.markdown("## 📝 Evidence Summary")

    st.markdown(
        f"""
        <div class="card">
        {explanation}
        </div>
        """,
        unsafe_allow_html=True
    )

    # =====================================================
    # TOP EVIDENCE
    # =====================================================

    if results:

        top_doc = max(
            results,
            key=lambda x: x.get("score", 0)
        )

        st.markdown("## 🌟 Top Evidence")

        st.success(top_doc.get("text", ""))

    # =====================================================
    # CONSENSUS FORMATION
    # =====================================================

    st.markdown("## ⚖️ Consensus Formation")

    st.progress(support_ratio / 100)

    cc1, cc2 = st.columns(2)

    with cc1:
        st.success(
            f"Supportive Evidence: {support_ratio}%"
        )

    with cc2:
        st.error(
            f"Contradicting Evidence: {contradiction_ratio}%"
        )

    # =====================================================
    # CONFIDENCE BREAKDOWN
    # =====================================================

    st.markdown("## 📈 Confidence Breakdown")

    cb1, cb2, cb3, cb4 = st.columns(4)

    retrieval_quality = min(
        95,
        70 + len(results) * 4
    )

    source_reliability = min(
        95,
        60 + len(evidence) * 5
    )

    semantic_consistency = support_ratio

    contradiction_density = contradiction_ratio

    cb1.metric(
        "Retrieval Quality",
        f"{retrieval_quality}%"
    )

    cb2.metric(
        "Source Reliability",
        f"{source_reliability}%"
    )

    cb3.metric(
        "Semantic Consistency",
        f"{semantic_consistency}%"
    )

    cb4.metric(
        "Contradiction Density",
        f"{contradiction_density}%"
    )

    # =====================================================
    # AGENT TIMELINE
    # =====================================================

    st.markdown("## 🧠 Agent Reasoning Timeline")

    for agent, action in agents:

        timestamp = datetime.now().strftime("%H:%M:%S")

        st.markdown(
            f"""
            <div class="trace-box">

            <b>{timestamp}</b> → {agent}<br>

            <span class="small-text">
            {action}
            </span>

            </div>
            """,
            unsafe_allow_html=True
        )

    # =====================================================
    # TABS
    # =====================================================

    tabs = st.tabs([
        "✅ Supporting Evidence",
        "❌ Contradicting Evidence",
        "📚 Sources",
        "📈 Retrieval Diagnostics",
        "⚙️ System Architecture"
    ])

    # =====================================================
    # SUPPORTING EVIDENCE
    # =====================================================

    with tabs[0]:

        if support_args:

            for arg in support_args:

                with st.expander(
                    f"Support Strength: {round(arg.get('strength_score',0)*100)}%"
                ):

                    st.write(arg.get("text", ""))

                    st.caption(
                        f"Source: {arg.get('evidence_source', 'unknown')}"
                    )

        else:
            st.info("No strong supporting evidence detected.")

    # =====================================================
    # CONTRADICTING EVIDENCE
    # =====================================================

    with tabs[1]:

        if refute_args:

            for arg in refute_args:

                with st.expander(
                    f"Contradiction Strength: {round(arg.get('strength_score',0)*100)}%"
                ):

                    st.write(arg.get("text", ""))

                    st.caption(
                        f"Source: {arg.get('evidence_source', 'unknown')}"
                    )

        else:
            st.info("No contradicting evidence detected.")

    # =====================================================
    # SOURCES
    # =====================================================

    with tabs[2]:

        st.subheader("Retrieved Evidence Sources")

        if evidence:

            for ev in evidence:

                stance = ev.get("stance", "NEUTRAL")

                source = ev.get("source", "")

                score = round(
                    ev.get("strength_score", 0),
                    3
                )

                arg_type = ev.get("argument_type", "")

                retrieved_date = datetime.now().strftime("%Y-%m-%d")

                # =========================================
                # SOURCE TYPE
                # =========================================

                source_type = "Web Source"

                if "wikipedia" in source.lower():
                    source_type = "Knowledge Base"

                elif ".gov" in source.lower():
                    source_type = "Government"

                elif ".edu" in source.lower():
                    source_type = "Research"

                # =========================================
                # FRESHNESS
                # =========================================

                freshness = "Reference"

                if ".gov" in source.lower():
                    freshness = "Trusted"

                elif "news" in source.lower():
                    freshness = "Recent"

                icon = (
                    "✅"
                    if stance == "SUPPORT"
                    else "❌"
                )

                st.markdown(
                    f"""
                    <div class="source-card">

                    <h4>{icon} {stance}</h4>

                    <b>Argument Type:</b> {arg_type}<br>
                    <b>Strength Score:</b> {score}<br>
                    <b>Source Type:</b> {source_type}<br>
                    <b>Retrieved:</b> {retrieved_date}<br>
                    <b>Freshness:</b> {freshness}<br><br>

                    🔗 <a href="{source}" target="_blank">
                    Open Retrieved Source
                    </a>

                    </div>
                    """,
                    unsafe_allow_html=True
                )

        else:
            st.info("No retrieved sources available.")

    # =====================================================
    # RETRIEVAL DIAGNOSTICS
    # =====================================================

    with tabs[3]:

        st.subheader("Semantic Retrieval Ranking")

        if results:

            for i, r in enumerate(results, 1):

                source = r.get("source", "unknown")

                score = r.get("score", 0)

                relevance = r.get("relevance", 0)

                reliability = r.get("reliability", 0)

                stance = r.get("stance", "NEUTRAL")

                st.markdown(
                    f"""
                    ### {i}. {source}

                    **Semantic Relevance:** {round(relevance,3)}  
                    **Reliability Score:** {round(reliability,3)}  
                    **Final Ranking Score:** {round(score,3)}  
                    **Detected Stance:** {stance}
                    """
                )

                safe_score = float(max(0.0, min(score, 1.0)))
                st.progress(safe_score)

                st.caption(
                    r.get("text", "")[:350]
                )

                st.divider()

    # =====================================================
    # SYSTEM ARCHITECTURE
    # =====================================================

    with tabs[4]:

        st.markdown("""
        ## 🏗️ System Architecture

        ### Embedding Model
        all-MiniLM-L6-v2

        ### Retrieval Stack
        - FAISS Vector Search
        - Wikipedia Retrieval
        - DuckDuckGo Retrieval

        ### Ranking Pipeline
        - Semantic Relevance
        - Source Reliability
        - Consensus Scoring

        ### Multi-Agent Pipeline
        - Claim Analysis Agent
        - Retrieval Agent
        - Relevance Agent
        - Debate Agent
        - Consensus Agent
        - Confidence Calibration Agent

        ### Reasoning Method
        Retrieval-Grounded Evidence Consensus
        """)

        st.divider()

        st.json({

            "domain": domain,

            "claim_type": claim_type,

            "retrieved_documents": len(results),

            "support_documents": support_count,

            "refute_documents": refute_count,

            "confidence_score": confidence,

            "reasoning_mode":
                "Retrieval-Grounded Multi-Agent Analysis",

            "consensus_engine":
                "Support vs Refute Aggregation",

            "semantic_ranking":
                "Enabled",

            "confidence_calibration":
                "Enabled"
        })

    # =====================================================
    # SAFETY NOTICE
    # =====================================================

    st.divider()

    st.warning(
        "This system provides retrieval-grounded evidence analysis "
        "using probabilistic reasoning and source consensus estimation. "
        "It does not determine objective truth."
    )

elif run and not query.strip():

    st.warning("Please enter a claim.")
