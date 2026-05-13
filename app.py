import streamlit as st
from datetime import date

# =========================================================
# PAGE CONFIG
# =========================================================
st.set_page_config(
    page_title="Son Of Black - Music Business Operating System",
    layout="wide",
)

# =========================================================
# MOCK DATA
# =========================================================

artist_journey_steps = [
    "✅ Strategy Session Completed",
    "✅ Revenue & Rights Diagnostic Completed",
    "✅ AI Insight Processing Completed",
    "🟡 Publishing Infrastructure Setup",
    "🟡 Release Campaign Activation",
    "⬜ Revenue Visibility Dashboard Activation",
    "⬜ Catalog Expansion Planning",
]

business_assets = [
    "Publishing Agreements",
    "Royalty Split Documentation",
    "Release Metadata Package",
    "Campaign Creative Assets",
    "Artist Brand Positioning File",
]

operations_pipeline = [
    ("Lead Capture", 18),
    ("Strategy Sessions", 7),
    ("Proposal Review", 5),
    ("Negotiation", 2),
    ("Onboarding", 4),
    ("System Installation", 6),
    ("Active Clients", 9),
]

marketing_tasks = [
    {
        "task": "Prepare TikTok rollout strategy",
        "client": "Nova",
        "deadline": "May 16",
    },
    {
        "task": "Finalize release campaign assets",
        "client": "Luna Echo",
        "deadline": "May 18",
    },
]

operations_tasks = [
    {
        "task": "Upload final distribution metadata",
        "client": "Project Atlas",
        "deadline": "May 20",
    },
    {
        "task": "Approve publishing registration",
        "client": "Nova",
        "deadline": "May 17",
    },
]

finance_tasks = [
    {
        "task": "Review royalty allocation structure",
        "client": "Luna Echo",
        "deadline": "May 19",
    },
    {
        "task": "Verify DSP payout inconsistencies",
        "client": "Project Atlas",
        "deadline": "May 21",
    },
]

# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.title("SON OF BLACK")

selected_role = st.sidebar.selectbox(
    "Select Operational Role",
    [
        "Artist Command Center",
        "Label Operations Control",
        "Execution Department",
    ],
)

st.sidebar.markdown("---")

st.sidebar.write(f"Date: {date.today()}")

st.sidebar.markdown("---")

st.sidebar.caption(
    "Centralized music business operating environment."
)

# =========================================================
# HEADER
# =========================================================

st.title("Music Business Operating System")

st.caption(
    "A centralized operational ecosystem designed to transform fragmented artist workflows into structured, scalable music business operations."
)

st.markdown("---")

# =========================================================
# ARTIST COMMAND CENTER
# =========================================================

if selected_role == "Artist Command Center":

    st.header("Artist Command Center")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Current Phase", "System Activation")

    with col2:
        st.metric("Revenue Sources Tracked", "7")

    with col3:
        st.metric("Pending Approvals", "3")

    with col4:
        st.metric("Next Strategy Call", "Friday 2 PM")

    st.markdown("---")

    left, right = st.columns([2, 1])

    # =====================================================
    # LEFT SIDE
    # =====================================================

    with left:

        st.subheader("Business Installation Progress")

        for step in artist_journey_steps:
            st.write(step)

        st.markdown("---")

        st.subheader("Revenue & Rights Visibility")

        rev_col1, rev_col2, rev_col3 = st.columns(3)

        with rev_col1:
            st.metric("Royalty Systems Active", "4")

        with rev_col2:
            st.metric("Rights Issues Found", "2")

        with rev_col3:
            st.metric("Catalog Health Score", "82%")

        st.markdown("---")

        st.subheader("Client Action Items")

        st.checkbox("Approve release rollout strategy")
        st.checkbox("Upload final master files")
        st.checkbox("Review royalty split structure")
        st.checkbox("Confirm publishing registration details")

        st.markdown("---")

        st.subheader("Transformation Journey")

        transformation_steps = [
            "✅ Diagnostic & Analysis",
            "✅ Strategic Positioning",
            "🟡 Marketing System Activation",
            "🟡 Release Workflow Installation",
            "⬜ Revenue Optimization",
            "⬜ Long-Term Scaling System",
        ]

        for item in transformation_steps:
            st.write(item)

    # =====================================================
    # RIGHT SIDE
    # =====================================================

    with right:

        st.subheader("AI Strategic Insights")

        st.info(
            "AI identified inconsistent release scheduling patterns affecting audience retention."
        )

        st.info(
            "Publishing infrastructure setup is currently the highest priority operational dependency."
        )

        st.markdown("---")

        st.subheader("Business Assets")

        for asset in business_assets:
            st.success(asset)

        st.markdown("---")

        st.subheader("Current Focus")

        st.warning(
            "Primary focus this week: release infrastructure alignment and audience activation."
        )

# =========================================================
# LABEL OPERATIONS CONTROL
# =========================================================

elif selected_role == "Label Operations Control":

    st.header("Label Operations Control")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Active Clients", "12")

    with col2:
        st.metric("System Installations", "5")

    with col3:
        st.metric("Revenue Audits Running", "3")

    with col4:
        st.metric("Strategy Calls Today", "4")

    st.markdown("---")

    left, right = st.columns([2, 1])

    # =====================================================
    # LEFT SIDE
    # =====================================================

    with left:

        st.subheader("Client Acquisition & Delivery Pipeline")

        pipeline_cols = st.columns(len(operations_pipeline))

        for idx, stage in enumerate(operations_pipeline):

            with pipeline_cols[idx]:
                st.markdown(f"### {stage[0]}")
                st.metric("Clients", stage[1])

        st.markdown("---")

        st.subheader("Operational Alerts")

        st.warning(
            "Nova has incomplete publishing registration documentation."
        )

        st.warning(
            "Luna Echo revenue visibility dashboard requires verification."
        )

        st.warning(
            "Project Atlas release assets pending approval."
        )

        st.markdown("---")

        st.subheader("Client Journey Tracking")

        journey_steps = [
            "✅ Strategy Session",
            "✅ AI Diagnostic Processing",
            "✅ Proposal Delivery",
            "🟡 Contract Finalization",
            "🟡 Financial Infrastructure Setup",
            "⬜ Marketing System Activation",
            "⬜ Revenue Optimization",
        ]

        for item in journey_steps:
            st.write(item)

    # =====================================================
    # RIGHT SIDE
    # =====================================================

    with right:

        st.subheader("AI Operational Feed")

        st.info(
            "AI detected repeated onboarding delays during publishing rights verification."
        )

        st.info(
            "Three active clients have upcoming release deadlines within the next 7 days."
        )

        st.info(
            "Revenue fragmentation patterns detected across multiple DSP reporting systems."
        )

        st.markdown("---")

        st.subheader("Internal Operations Notes")

        st.text_area(
            "Operations Notes",
            value="""
Coordinate contract approvals before Friday.
Verify DSP payout mapping for active clients.
Review onboarding bottlenecks with operations team.
""",
            height=220,
        )

# =========================================================
# EXECUTION DEPARTMENT
# =========================================================

elif selected_role == "Execution Department":

    st.header("Execution Department")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Assigned Tasks", "14")

    with col2:
        st.metric("Marketing Tasks", "5")

    with col3:
        st.metric("Operations Tasks", "4")

    with col4:
        st.metric("Finance Tasks", "5")

    st.markdown("---")

    left, right = st.columns([2, 1])

    # =====================================================
    # LEFT SIDE
    # =====================================================

    with left:

        st.subheader("Marketing Department")

        for item in marketing_tasks:

            with st.container(border=True):

                st.markdown(f"### {item['task']}")
                st.write(f"Client: {item['client']}")
                st.write(f"Deadline: {item['deadline']}")

        st.markdown("---")

        st.subheader("Operational Department")

        for item in operations_tasks:

            with st.container(border=True):

                st.markdown(f"### {item['task']}")
                st.write(f"Client: {item['client']}")
                st.write(f"Deadline: {item['deadline']}")

        st.markdown("---")

        st.subheader("Financial Department")

        for item in finance_tasks:

            with st.container(border=True):

                st.markdown(f"### {item['task']}")
                st.write(f"Client: {item['client']}")
                st.write(f"Deadline: {item['deadline']}")

        st.markdown("---")

        st.subheader("Deliverable Submission")

        st.file_uploader(
            "Upload finalized operational assets"
        )

    # =====================================================
    # RIGHT SIDE
    # =====================================================

    with right:

        st.subheader("Client Context")

        st.info(
            "Nova campaign focuses on audience acquisition and long-term fan retention systems."
        )

        st.info(
            "Luna Echo prioritizes premium brand positioning and catalog expansion."
        )

        st.info(
            "Project Atlas requires urgent metadata verification before distribution."
        )

        st.markdown("---")

        st.subheader("AI Workflow Support")

        st.success(
            "AI recommends prioritizing release asset approvals before campaign activation."
        )

        st.success(
            "AI identified missing royalty split data for one collaborator."
        )

        st.markdown("---")

        st.subheader("Recent Operational Updates")

        st.success("Publishing registration approved for Nova")
        st.success("Revenue dashboard activated for Luna Echo")
        st.success("Release timeline updated for Project Atlas")

# =========================================================
# FOOTER
# =========================================================

st.markdown("---")

st.caption(
    "Prototype operational ecosystem inspired by structured music business transformation, centralized operational control, and AI-assisted workflow visibility."
)
