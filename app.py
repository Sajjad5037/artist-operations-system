import streamlit as st
from datetime import date

st.set_page_config(
    page_title="Music Business Operations Portal",
    layout="wide",
)

# ============================
# Mock Data
# ============================
artist_tasks = [
    "Upload final cover artwork",
    "Approve release strategy",
    "Submit updated artist bio",
]

admin_pipeline = [
    ("New Lead", 4),
    ("Discovery", 3),
    ("Onboarding", 2),
    ("Active Clients", 6),
]

team_tasks = [
    {
        "task": "Prepare Instagram campaign assets",
        "client": "Nova",
        "deadline": "May 16",
    },
    {
        "task": "Finalize release metadata",
        "client": "Luna Echo",
        "deadline": "May 18",
    },
]

# ============================
# Sidebar
# ============================
st.sidebar.title("Operations Portal")

selected_role = st.sidebar.selectbox(
    "Select User Role",
    [
        "Artist / Client",
        "Admin / Operations",
        "Team Member",
    ],
)

st.sidebar.markdown("---")
st.sidebar.write(f"Date: {date.today()}")

# ============================
# Shared Header
# ============================
st.title("Music Business Operations Portal")
st.caption(
    "A lightweight operational command center prototype focused on clarity, workflow visibility, and structured execution."
)

st.markdown("---")

# ============================
# Artist Dashboard
# ============================
if selected_role == "Artist / Client":

    st.header("Artist Workspace")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Current Phase", "Campaign Setup")

    with col2:
        st.metric("Pending Tasks", "3")

    with col3:
        st.metric("Next Meeting", "Friday 2 PM")

    st.markdown("---")

    left, right = st.columns([2, 1])

    with left:
        st.subheader("Project Timeline")

        timeline_steps = [
            "✅ Onboarding Complete",
            "✅ Strategy Session Complete",
            "🟡 Marketing Campaign Setup",
            "⬜ Release Launch",
            "⬜ Analytics Review",
        ]

        for step in timeline_steps:
            st.write(step)

        st.markdown("---")

        st.subheader("Action Items")

        for task in artist_tasks:
            st.checkbox(task)

    with right:
        st.subheader("AI Session Summary")

        st.info(
            "Your latest strategy session focused on improving audience consistency, release scheduling, and content alignment across platforms."
        )

        st.subheader("Files & Assets")

        st.success("cover_art_final.png")
        st.success("release_plan.pdf")
        st.success("artist_brand_kit.zip")

# ============================
# Admin Dashboard
# ============================
elif selected_role == "Admin / Operations":

    st.header("Operations Command Center")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Active Clients", "12")

    with col2:
        st.metric("Pending Approvals", "5")

    with col3:
        st.metric("Overdue Tasks", "2")

    with col4:
        st.metric("Meetings Today", "4")

    st.markdown("---")

    left, right = st.columns([2, 1])

    with left:
        st.subheader("Client Pipeline")

        pipeline_cols = st.columns(len(admin_pipeline))

        for idx, stage in enumerate(admin_pipeline):
            with pipeline_cols[idx]:
                st.markdown(f"### {stage[0]}")
                st.metric("Clients", stage[1])

        st.markdown("---")

        st.subheader("Operational Alerts")

        st.warning("Nova is missing release artwork approval")
        st.warning("Luna Echo contract review pending")
        st.warning("Campaign assets delayed for Project Atlas")

    with right:
        st.subheader("AI Operational Feed")

        st.info(
            "AI identified repeated delays during onboarding documentation collection."
        )

        st.info(
            "Three active clients have upcoming release deadlines within 7 days."
        )

        st.subheader("Internal Notes")

        st.text_area(
            "Operations Notes",
            value="Coordinate marketing approvals before Friday strategy calls.",
            height=150,
        )

# ============================
# Team Member Dashboard
# ============================
elif selected_role == "Team Member":

    st.header("Execution Workspace")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Assigned Tasks", "6")

    with col2:
        st.metric("Due This Week", "4")

    with col3:
        st.metric("Pending Reviews", "2")

    st.markdown("---")

    left, right = st.columns([2, 1])

    with left:
        st.subheader("Assigned Work")

        for item in team_tasks:
            with st.container(border=True):
                st.markdown(f"### {item['task']}")
                st.write(f"Client: {item['client']}")
                st.write(f"Deadline: {item['deadline']}")

        st.markdown("---")

        st.subheader("Deliverable Upload")

        st.file_uploader("Upload completed assets")

    with right:
        st.subheader("Client Context")

        st.info(
            "Nova campaign focuses on audience retention and pre-release engagement."
        )

        st.info(
            "Luna Echo prioritizes premium branding consistency across platforms."
        )

        st.subheader("Recent Updates")

        st.success("Artwork approved for Nova")
        st.success("Release timeline updated for Luna Echo")

# ============================
# Footer
# ============================
st.markdown("---")
st.caption(
    "Prototype focused on operational clarity, workflow visibility, and role-based system architecture."
)
