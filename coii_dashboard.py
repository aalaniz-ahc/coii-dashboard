import streamlit as st
import pandas as pd
from datetime import datetime, date

# Page config
st.set_page_config(
    page_title="Circle Oak II Dashboard",
    page_icon="🏗️",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1e3a5f;
    }
    .sub-header {
        font-size: 1.1rem;
        color: #64748b;
    }
    .metric-card {
        background: linear-gradient(135deg, #1e3a5f 0%, #2d5a87 100%);
        padding: 1.5rem;
        border-radius: 12px;
        color: white;
    }
    .urgent-badge {
        background-color: #dc2626;
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 9999px;
        font-size: 0.75rem;
        font-weight: 600;
    }
    .upcoming-badge {
        background-color: #f59e0b;
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 9999px;
        font-size: 0.75rem;
        font-weight: 600;
    }
    .completed-badge {
        background-color: #10b981;
        color: white;
        padding: 0.25rem 0.75rem;
        border-radius: 9999px;
        font-size: 0.75rem;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<p class="main-header">🏗️ Circle Oak II Dashboard</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Knowledge Transfer & Project Tracker | Prepared for Arturo Alaniz</p>', unsafe_allow_html=True)

# Countdown to feasibility deadline
feasibility_date = date(2026, 1, 26)
today = date.today()
days_remaining = (feasibility_date - today).days

if days_remaining > 0:
    st.error(f"⚠️ **FEASIBILITY DEADLINE:** {days_remaining} days until $200K earnest money goes hard (January 26, 2026)")
elif days_remaining == 0:
    st.error("⚠️ **FEASIBILITY DEADLINE IS TODAY!** $200K earnest money goes hard!")
else:
    st.warning(f"Feasibility period ended {abs(days_remaining)} days ago")

st.divider()

# Tabs
tab1, tab2, tab3, tab4, tab5 = st.tabs(["📊 Overview", "📅 Timeline", "👥 Contacts", "✅ Action Items", "🔧 Key Decisions"])

# =============================================================================
# TAB 1: OVERVIEW
# =============================================================================
with tab1:
    st.header("Project Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Units", "336-345", "28 UPA")
    with col2:
        st.metric("Site Size", "12.3-13 acres")
    with col3:
        st.metric("Total Basis", "$180,713/unit")
    with col4:
        st.metric("Target IRR", "23.3%")

    st.subheader("Project Details")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**Location & Jurisdiction**")
        project_info = {
            "Address": "4435 FM 762 Rd, Richmond, TX 77469",
            "County": "Fort Bend County",
            "Municipality": "City of Richmond",
            "Utility District": "MUD 207",
            "Master Plan": "Harvest Green (Johnson Development)",
            "Product Type": "Attainable Multifamily Housing"
        }
        for key, value in project_info.items():
            st.write(f"**{key}:** {value}")

    with col2:
        st.markdown("**Financial Metrics**")
        financial_info = {
            "Hard Cost": "$138/SF",
            "Unlevered ROC": "6.88%",
            "Equity Multiple": "1.86x",
            "Exit Cap Rate": "5.5%",
            "Market Rent": "~$1.70/SF ($1,547/unit avg)"
        }
        for key, value in financial_info.items():
            st.write(f"**{key}:** {value}")

    st.subheader("Capital Structure")

    capital_data = pd.DataFrame({
        "Partner": ["Allen Harrison Company", "Fundrise", "The George Foundation", "HW (Lender)"],
        "Role": ["Developer / GP", "LP / Equity Partner", "Land Seller (potential capital)", "Construction Financing"]
    })
    st.table(capital_data)

    st.markdown("**Pre-Development Spend:**")
    st.write("- Through DD: $570,000 (approved)")
    st.write("- CD ICOM Request: $500,000 (requested Dec 2025)")
    st.write("- **Total Exposure: $1,070,000**")

# =============================================================================
# TAB 2: TIMELINE
# =============================================================================
with tab2:
    st.header("Project Timeline")

    st.subheader("Upcoming Milestones (January 2026)")

    jan_milestones = [
        {"Date": "Jan 6", "Milestone": "B2 Design DD Presentation", "Status": "Upcoming"},
        {"Date": "Jan 7", "Milestone": "50% CD Coordination Check Set", "Status": "Upcoming"},
        {"Date": "Jan 9", "Milestone": "ARC 1st Submission", "Status": "Upcoming"},
        {"Date": "Jan 9", "Milestone": "Site Development Permit submission", "Status": "Upcoming"},
        {"Date": "Jan 13", "Milestone": "IGMP Update (100% DD pricing)", "Status": "Upcoming"},
        {"Date": "Jan 26", "Milestone": "FEASIBILITY ENDS - $200K GOES HARD", "Status": "🚨 CRITICAL"},
        {"Date": "Jan 27", "Milestone": "50% CD / Permit / FGMP", "Status": "Upcoming"},
    ]

    for m in jan_milestones:
        if "CRITICAL" in m["Status"]:
            st.error(f"**{m['Date']}** - {m['Milestone']}")
        else:
            st.info(f"**{m['Date']}** - {m['Milestone']}")

    st.subheader("February - April 2026")

    future_milestones = [
        {"Date": "Feb 25", "Milestone": "INITIAL CLOSING", "Status": "Scheduled"},
        {"Date": "Mar 3", "Milestone": "75% CD - Consultants issue to WPI", "Status": "Scheduled"},
        {"Date": "Apr 21", "Milestone": "100% CD - Consultants issue to WPI", "Status": "Scheduled"},
        {"Date": "Jun 2026", "Milestone": "CONSTRUCTION START", "Status": "Scheduled"},
    ]

    for m in future_milestones:
        st.success(f"**{m['Date']}** - {m['Milestone']}")

    st.subheader("Completed Milestones")

    with st.expander("View completed milestones"):
        completed = [
            "Jul 30, 2025 - Feasibility Start",
            "Oct 2025 - Phase I ESA Completed",
            "Oct 30, 2025 - 100% SD Delivered",
            "Nov 4, 2025 - Pre-Application Conference",
            "Dec 9-11, 2025 - 100% DD Received",
            "Dec 12, 2025 - CD Kick-off",
            "Dec 31, 2025 - Kim Nettles' Last Day"
        ]
        for item in completed:
            st.write(f"✅ {item}")

# =============================================================================
# TAB 3: CONTACTS
# =============================================================================
with tab3:
    st.header("Contact Directory")

    # Search
    search = st.text_input("🔍 Search contacts", "")

    # Filter
    filter_options = ["All", "AHC Team", "Architects", "Civil", "Consultants", "Partners", "Government"]
    selected_filter = st.selectbox("Filter by category", filter_options)

    # Contact data with context
    contacts = [
        {
            "category": "AHC Team",
            "name": "Paul Forbes",
            "title": "Executive (Contract Signer)",
            "company": "Allen Harrison Company",
            "email": "pforbes@allenharrisonco.com",
            "phone": "",
            "context": "New contract signer (replaced Mitchell Hanzik). Executive oversight for COII. Kim's departure notice identified Paul and Arturo as new Owner Representatives.",
            "priority": True
        },
        {
            "category": "AHC Team",
            "name": "Angela Cornett",
            "title": "Director of Preconstruction",
            "company": "Allen Harrison Company",
            "email": "acornett@allenharrisonco.com",
            "phone": "832.296.7397",
            "context": "Key contact for all budget/pricing matters. Delivered SD IGMP package (Nov 21), confirmed hard cost estimate updates. IGMP came down $0.34/NRSF. Next deliverable: 100% DD IGMP on Jan 13.",
            "priority": True
        },
        {
            "category": "AHC Team",
            "name": "Sylvan Schurwanz",
            "title": "Director of Architecture & Planning",
            "company": "Allen Harrison Company",
            "email": "sschurwanz@allenharrisonco.com",
            "phone": "512.879.7827",
            "context": "Internal architecture lead. Recommended early consultant engagements in September (Topo Survey, SIR, Phase I ESA, etc.). Coordinates between internal team and external architects.",
            "priority": False
        },
        {
            "category": "AHC Team",
            "name": "Shawn Bertrand",
            "title": "VP of Construction",
            "company": "Allen Harrison Company",
            "email": "sbertrand@allenharrisonco.com",
            "phone": "713.391.7799",
            "context": "Construction oversight. Key input on package locker design - recommended reducing conduit from 2\" to 1\". Will be primary contact during construction phase.",
            "priority": False
        },
        {
            "category": "Civil",
            "name": "Dan Elkins, P.E.",
            "title": "Vice President",
            "company": "Kimley-Horn",
            "email": "dan.elkins@kimley-horn.com",
            "phone": "949.300.9570 (cell)",
            "context": "Primary civil engineer - very responsive. Delivered SIR, civil design proposal, earthwork balance, preliminary survey. Led water loop decision (two loops + pump house = ~$200K savings). Flagged realistic SD timeline. Coordinates with LJA on master plan items.",
            "priority": True
        },
        {
            "category": "Civil",
            "name": "Nicholas Hollek",
            "title": "Project Manager, Land Development",
            "company": "LJA Engineering",
            "email": "nhollek@lja.com",
            "phone": "",
            "context": "Master plan civil engineer (seller's engineer). Coordinates plat, utilities, TxDOT schedules. Handles FM 762 TxDOT permit applications for both AHC and WJ Interests. Key liaison between COII and master plan infrastructure.",
            "priority": True
        },
        {
            "category": "Architects",
            "name": "Monica Ma",
            "title": "Project Manager",
            "company": "W Partnership, Inc.",
            "email": "Monica.Ma@WPartnership.com",
            "phone": "713.343.7663",
            "context": "Primary architect contact. Delivered site plan versions (v1-v8), unit layouts (A2, A2-HC, B1.1, B1.1-HC), building elevations, clubhouse massing studies. Key coordinator for all architectural deliverables. Buildings #2 and #6 mirrored per v8.",
            "priority": True
        },
        {
            "category": "Architects",
            "name": "Jessica Zuniga",
            "title": "Project Manager",
            "company": "B2 Design Company",
            "email": "jessica.zuniga@b2designco.com",
            "phone": "",
            "context": "Interior design PM. SD presentation Dec 3, DD presentation scheduled Jan 6. Kim provided SD comments Dec 9. AHC feedback on B2 DD due Jan 9. Using essence guide from other projects - may need project-specific updates.",
            "priority": True
        },
        {
            "category": "Partners",
            "name": "Roger Adamson",
            "title": "CEO",
            "company": "The George Foundation",
            "email": "roger@thegeorgefoundation.org",
            "phone": "",
            "context": "Land seller and potential capital partner. $200K earnest money with George Foundation. Requested Phase II unit count for MUD bond analysis. Discussing with trustees about potential capital contribution. Key relationship for land deal success.",
            "priority": True
        },
        {
            "category": "Partners",
            "name": "Bill Jameson",
            "title": "",
            "company": "WJ Interests, LLC",
            "email": "billj@wjwealth.com",
            "phone": "",
            "context": "Adjacent landowner. FM 762 cost sharing discussions - meeting held Dec 19. Two TxDOT permit applications needed (one from each party). LJA coordinating for both. Key partner for road improvements.",
            "priority": False
        },
        {
            "category": "Partners",
            "name": "Whit Booth",
            "title": "",
            "company": "Fundrise",
            "email": "whit@fundrise.com",
            "phone": "",
            "context": "LP equity partner. Due diligence kicked off September 2025. Financial model with LP structure inputs sent Sep 5. Active review process - respond promptly to any information requests.",
            "priority": True
        },
        {
            "category": "Government",
            "name": "Matthew Roberts",
            "title": "Planning Department",
            "company": "City of Richmond, TX",
            "email": "mroberts@richmondtx.gov",
            "phone": "",
            "context": "Primary City contact. Pre-Application Conference held Nov 4. Site Development Permit submission due Jan 9. Follow-up from pre-app conference Dec 12. Introduction email recommended.",
            "priority": True
        },
        {
            "category": "Consultants",
            "name": "Paul Contorno",
            "title": "MEP Lead",
            "company": "Jordan Skala Engineers",
            "email": "pcontorno@jordanskala.com",
            "phone": "",
            "context": "MEP engineering lead. Key input on water loop design decision (two loops, pump house, 3-phase power, joint trenching). Coordinates fire/plumbing with Robert Hoffart.",
            "priority": False
        },
        {
            "category": "Consultants",
            "name": "John Coulson, P.E.",
            "title": "Principal",
            "company": "Integrity Structural",
            "email": "john@integritystructural.com",
            "phone": "832.457.0371",
            "context": "Structural engineering lead. Coordinating with Nandini Banerjee. Delivering structural components for CD package.",
            "priority": False
        },
        {
            "category": "Government",
            "name": "Cathy Orsak",
            "title": "",
            "company": "Select Title LLC",
            "email": "cathy.orsak@selecttitle.com",
            "phone": "",
            "context": "Title company contact. Received $200K earnest money wire Jul 30. Handling Phase II title work. Coordinate with Taylor Lamb (AHC) for Initial Closing Feb 25.",
            "priority": False
        },
    ]

    # Filter contacts
    filtered_contacts = contacts
    if selected_filter != "All":
        filtered_contacts = [c for c in contacts if c["category"] == selected_filter]
    if search:
        search_lower = search.lower()
        filtered_contacts = [c for c in filtered_contacts if
                          search_lower in c["name"].lower() or
                          search_lower in c["company"].lower() or
                          search_lower in c.get("context", "").lower()]

    # Display contacts
    for contact in filtered_contacts:
        with st.container():
            col1, col2 = st.columns([1, 2])
            with col1:
                priority_badge = "⭐ Key Contact" if contact["priority"] else ""
                st.markdown(f"**{contact['name']}** {priority_badge}")
                st.write(f"*{contact['title']}*")
                st.write(f"🏢 {contact['company']}")
                if contact["email"]:
                    st.write(f"📧 {contact['email']}")
                if contact["phone"]:
                    st.write(f"📱 {contact['phone']}")
            with col2:
                st.markdown("**📋 Relationship Context:**")
                st.write(contact["context"])
            st.divider()

# =============================================================================
# TAB 4: ACTION ITEMS
# =============================================================================
with tab4:
    st.header("Action Items & Checklist")

    st.subheader("🚨 CRITICAL - January 2026")

    critical_items = [
        ("Feasibility Period Ends (Jan 26)", "$200K earnest money goes hard - ensure all feasibility items complete"),
        ("IGMP Update (Jan 13)", "100% DD pricing update from Angela Cornett"),
        ("ARC Submission (Jan 9)", "First submission to Harvest Green Architectural Review Committee"),
        ("Site Development Permit (Jan 9)", "Civil submission to City of Richmond"),
        ("B2 Design DD Presentation (Jan 6)", "Interior Design DD presentation - provide feedback by Jan 9"),
        ("Fort Bend Fire Code Verification", "VERIFY if 2024 Fire Code adopted - affects attic sprinkling requirements"),
    ]

    for item, description in critical_items:
        checked = st.checkbox(f"**{item}**", key=f"critical_{item}")
        st.caption(description)

    st.subheader("📋 High Priority - February-March 2026")

    high_priority_items = [
        ("Initial Closing (Feb 25)", "Land acquisition with George Foundation - coordinate with Taylor Lamb and Select Title"),
        ("50% CD / Permit / FGMP (Jan 27-28)", "Coordination check Jan 7, consultants issue Jan 27"),
        ("75% CD (Mar 3-4)", "Coordination check Feb 16, AHC review comments due Mar 9"),
    ]

    for item, description in high_priority_items:
        checked = st.checkbox(f"**{item}**", key=f"high_{item}")
        st.caption(description)

    st.subheader("🔄 Ongoing Coordination")

    ongoing_items = [
        ("FM 762 Road Improvements", "Cost sharing with WJ Interests/George Foundation - follow up on Dec 19 meeting"),
        ("TxDOT Permitting", "Turn lanes, widening - confirm LJA submitted applications (26-28 weeks typical)"),
        ("Fundrise Due Diligence", "LP equity partner review - respond to information requests promptly"),
        ("George Foundation Capital", "Roger Adamson discussing with trustees - follow up after board meeting"),
    ]

    for item, description in ongoing_items:
        checked = st.checkbox(f"**{item}**", key=f"ongoing_{item}")
        st.caption(description)

    st.subheader("📨 Introduction Emails Needed")

    intro_items = [
        "Formal introduction to City of Richmond (Matthew Roberts)",
        "Formal introduction to Fundrise team",
        "Introduction to any consultants not yet contacted",
    ]

    for item in intro_items:
        st.checkbox(item, key=f"intro_{item}")

# =============================================================================
# TAB 5: KEY DECISIONS
# =============================================================================
with tab5:
    st.header("Key Decisions Made")

    decisions = [
        {
            "title": "Water/Fire System Configuration",
            "decision": "TWO LOOPS, PUMP HOUSE, 3-PHASE POWER, JOINT TRENCHING",
            "date": "October 30, 2025",
            "impact": "~$200K savings opportunity",
            "details": "Separate loops for fire and domestic water with centralized pump house. Joint trenching reduces excavation costs."
        },
        {
            "title": "Gas Service",
            "decision": "NOT PLANNED - Using propane for fire pits",
            "date": "November 13, 2025",
            "impact": "Avoids costly main extension",
            "details": "CenterPoint would require main extension from Manford Blvd. Propane tanks for fire pits only."
        },
        {
            "title": "Unit Types Standardized",
            "decision": "A2/A2-HC and B1.1/B1.1-HC with matching kitchen configs",
            "date": "November 10, 2025",
            "impact": "Construction efficiency",
            "details": "Standardized layouts received from W Partnership. HC units have accessible features."
        },
        {
            "title": "Package Lockers",
            "decision": "Parcel Pending - 9 indoor towers, 114 doors, 1\" conduit",
            "date": "December 22, 2025",
            "impact": "3:1 ratio for 336 units",
            "details": "Reduced conduit from 2\" to 1\" per Shawn Bertrand. Add conduit routing in slab for center island."
        },
        {
            "title": "Site Plan Finalized",
            "decision": "Version 8 - Buildings #2 and #6 mirrored",
            "date": "November 12, 2025",
            "impact": "Resolved setback issues",
            "details": "One carport moved, one eliminated due to 35' setback requirement."
        },
        {
            "title": "Building Design Source",
            "decision": "Reusing Gosling Oaks buildings and clubhouse",
            "date": "Throughout 2025",
            "impact": "Faster design timeline",
            "details": "SD-level plans from Gosling Oaks adapted for COII. Interior design essence guide may need project-specific updates."
        },
    ]

    for d in decisions:
        with st.expander(f"✅ {d['title']}"):
            st.markdown(f"**Decision:** {d['decision']}")
            st.markdown(f"**Date:** {d['date']}")
            st.markdown(f"**Impact:** {d['impact']}")
            st.write(d['details'])

    st.subheader("Permits & Reports Obtained")

    permits = [
        "✅ Phase I ESA - Final report delivered 10/23/25",
        "✅ Geotech - PSI mobilized, first draft before Thanksgiving",
        "✅ MUD 207 Will Serve Letter - Received",
        "✅ Gas Will Serve Letter - Received (not needed)",
        "✅ CenterPoint Addressing - Confirmed",
        "✅ Pre-Application Conference - Completed 11/4/25",
        "✅ Survey - Basic survey complete, ALTA from LJA available",
    ]

    for permit in permits:
        st.write(permit)

# Footer
st.divider()
st.caption("Circle Oak II Dashboard | Prepared January 2, 2026 | Based on analysis of 165 emails from Kim Nettles")
