"""
🎓 NIET Greater Noida Chatbot
AI-powered chatbot for Noida Institute of Engineering and Technology
Author: NIET College Chatbot Project
"""

import streamlit as st
import os
import re
from datetime import datetime

# ============================================
# PAGE CONFIGURATION
# ============================================
st.set_page_config(
    page_title="NIET College Chatbot",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ============================================
# CUSTOM CSS FOR MODERN UI
# ============================================
st.markdown("""
<style>
/* ---------- Global ---------- */
@import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@300;400;500;600;700&family=Inter:wght@300;400;500;600;700;800;900&display=swap');

html, body, [class*="st-"] {
    font-family: 'Inter', sans-serif;
}

/* Hide default Streamlit branding */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}

/* ---------- Keyframes ---------- */
@keyframes bgShift {
    0%   { background-position: 0% 50%; }
    50%  { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}
@keyframes glowPulse {
    0%, 100% { box-shadow: 0 0 15px rgba(0,255,200,0.15), 0 0 30px rgba(0,255,200,0.05); }
    50%      { box-shadow: 0 0 25px rgba(0,255,200,0.3), 0 0 50px rgba(0,255,200,0.1); }
}
@keyframes borderGlow {
    0%, 100% { border-color: rgba(0,255,200,0.2); }
    50%      { border-color: rgba(0,255,200,0.5); }
}
@keyframes fadeSlideUp {
    from { opacity: 0; transform: translateY(12px); }
    to   { opacity: 1; transform: translateY(0); }
}
@keyframes shimmer {
    0%   { background-position: -200% 0; }
    100% { background-position: 200% 0; }
}
@keyframes statusPulse {
    0%, 100% { opacity: 1; }
    50%      { opacity: 0.4; }
}

/* ---------- Background ---------- */
.stApp {
    background: linear-gradient(135deg, #020408 0%, #06090f 25%, #0a0e18 50%, #060d14 75%, #020408 100%);
    background-size: 400% 400%;
    animation: bgShift 20s ease infinite;
}

/* ---------- Sidebar ---------- */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #06090f 0%, #0a0f1a 40%, #0d1220 100%) !important;
    border-right: 1px solid rgba(0,255,200,0.08) !important;
    box-shadow: 4px 0 30px rgba(0,0,0,0.6);
}
section[data-testid="stSidebar"] .stMarkdown h1,
section[data-testid="stSidebar"] .stMarkdown h2,
section[data-testid="stSidebar"] .stMarkdown h3 {
    color: #00ffc8;
    font-family: 'JetBrains Mono', monospace;
    text-shadow: 0 0 20px rgba(0,255,200,0.3);
    letter-spacing: 0.05em;
}
section[data-testid="stSidebar"] .stMarkdown p,
section[data-testid="stSidebar"] .stMarkdown li {
    color: #6b7b8d;
    font-size: 0.88rem;
}

/* ---------- Title card ---------- */
.title-card {
    background: linear-gradient(135deg, rgba(0,255,200,0.04) 0%, rgba(0,150,255,0.03) 50%, rgba(120,0,255,0.03) 100%);
    border: 1px solid rgba(0,255,200,0.12);
    border-radius: 20px;
    padding: 2.2rem 2.8rem;
    margin-bottom: 1.8rem;
    backdrop-filter: blur(20px);
    text-align: center;
    position: relative;
    overflow: hidden;
    animation: fadeSlideUp 0.6s ease-out;
}
.title-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, transparent, #00ffc8, #0096ff, #7b00ff, transparent);
    background-size: 200% auto;
    animation: shimmer 3s linear infinite;
}
.title-card::after {
    content: '';
    position: absolute;
    bottom: 0; left: 0; right: 0;
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(0,255,200,0.2), transparent);
}
.title-card h1 {
    font-size: 2.4rem;
    font-weight: 800;
    background: linear-gradient(135deg, #00ffc8, #0096ff, #c084fc);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0.4rem;
    letter-spacing: -0.02em;
    text-shadow: none;
}
.title-card p {
    color: #4a5568;
    font-size: 0.95rem;
    margin: 0;
    font-family: 'JetBrains Mono', monospace;
    letter-spacing: 0.04em;
}

/* ---------- Status bar ---------- */
.status-bar {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 0.5rem;
    margin-top: 0.8rem;
    font-size: 0.75rem;
    color: #3a4a5c;
    font-family: 'JetBrains Mono', monospace;
}
.status-dot {
    width: 6px; height: 6px;
    background: #00ffc8;
    border-radius: 50%;
    animation: statusPulse 2s ease-in-out infinite;
    box-shadow: 0 0 8px rgba(0,255,200,0.5);
}

/* ---------- Chat bubbles ---------- */
.user-bubble {
    background: linear-gradient(135deg, rgba(0,150,255,0.15), rgba(120,0,255,0.12));
    border: 1px solid rgba(0,150,255,0.2);
    color: #c8d6e5;
    padding: 1rem 1.4rem;
    border-radius: 18px 18px 4px 18px;
    margin: 0.8rem 0;
    max-width: 75%;
    margin-left: auto;
    font-size: 0.95rem;
    line-height: 1.6;
    word-wrap: break-word;
    animation: fadeSlideUp 0.3s ease-out;
    position: relative;
    backdrop-filter: blur(10px);
}
.user-bubble::before {
    content: '▸ YOU';
    display: block;
    font-size: 0.65rem;
    color: #0096ff;
    font-family: 'JetBrains Mono', monospace;
    letter-spacing: 0.1em;
    margin-bottom: 0.4rem;
    font-weight: 600;
}
.bot-bubble {
    background: linear-gradient(135deg, rgba(0,255,200,0.04), rgba(0,255,200,0.02));
    border: 1px solid rgba(0,255,200,0.1);
    color: #a0b0c0;
    padding: 1rem 1.4rem;
    border-radius: 18px 18px 18px 4px;
    margin: 0.8rem 0;
    max-width: 75%;
    font-size: 0.95rem;
    line-height: 1.6;
    backdrop-filter: blur(10px);
    word-wrap: break-word;
    animation: fadeSlideUp 0.3s ease-out;
    position: relative;
}
.bot-bubble::before {
    content: '◈ NIET AI';
    display: block;
    font-size: 0.65rem;
    color: #00ffc8;
    font-family: 'JetBrains Mono', monospace;
    letter-spacing: 0.1em;
    margin-bottom: 0.4rem;
    font-weight: 600;
}
.bot-bubble strong { color: #00ffc8; }
.bot-bubble a { color: #0096ff; text-decoration: none; border-bottom: 1px solid rgba(0,150,255,0.3); transition: border-color 0.2s; }
.bot-bubble a:hover { border-color: #0096ff; }

/* ---------- Quick-fact cards ---------- */
.fact-card {
    background: rgba(0,255,200,0.02);
    border: 1px solid rgba(0,255,200,0.08);
    border-radius: 12px;
    padding: 0.85rem 1rem;
    margin-bottom: 0.5rem;
    transition: all 0.3s cubic-bezier(0.4,0,0.2,1);
    position: relative;
    overflow: hidden;
}
.fact-card::before {
    content: '';
    position: absolute;
    left: 0; top: 0; bottom: 0;
    width: 2px;
    background: linear-gradient(180deg, #00ffc8, transparent);
    opacity: 0;
    transition: opacity 0.3s;
}
.fact-card:hover {
    background: rgba(0,255,200,0.05);
    border-color: rgba(0,255,200,0.2);
    transform: translateX(4px);
}
.fact-card:hover::before { opacity: 1; }
.fact-card h4 {
    color: #00ffc8;
    margin: 0 0 0.15rem 0;
    font-size: 0.78rem;
    font-weight: 600;
    letter-spacing: 0.06em;
    font-family: 'JetBrains Mono', monospace;
    text-transform: uppercase;
}
.fact-card p {
    color: #7a8a9c;
    margin: 0;
    font-size: 0.82rem;
    line-height: 1.4;
}

/* ---------- Buttons ---------- */
div.stButton > button {
    background: linear-gradient(135deg, rgba(0,255,200,0.12), rgba(0,150,255,0.12)) !important;
    color: #00ffc8 !important;
    border: 1px solid rgba(0,255,200,0.25) !important;
    border-radius: 12px;
    padding: 0.55rem 1.6rem;
    font-weight: 600;
    font-size: 0.9rem;
    font-family: 'JetBrains Mono', monospace;
    letter-spacing: 0.04em;
    transition: all 0.3s cubic-bezier(0.4,0,0.2,1);
    box-shadow: 0 0 20px rgba(0,255,200,0.05);
    text-transform: uppercase;
}
div.stButton > button:hover {
    background: linear-gradient(135deg, rgba(0,255,200,0.2), rgba(0,150,255,0.2)) !important;
    border-color: rgba(0,255,200,0.5) !important;
    transform: translateY(-2px);
    box-shadow: 0 0 30px rgba(0,255,200,0.15), 0 4px 20px rgba(0,0,0,0.3);
    color: #00ffc8 !important;
}

/* ---------- Text input ---------- */
.stTextInput > div > div > input {
    background: rgba(0,255,200,0.03) !important;
    border: 1px solid rgba(0,255,200,0.12) !important;
    border-radius: 14px !important;
    color: #c8d6e5 !important;
    padding: 0.85rem 1.2rem !important;
    font-size: 0.95rem !important;
    font-family: 'Inter', sans-serif !important;
    transition: all 0.3s ease !important;
}
.stTextInput > div > div > input:focus {
    border-color: rgba(0,255,200,0.4) !important;
    box-shadow: 0 0 0 2px rgba(0,255,200,0.1), 0 0 20px rgba(0,255,200,0.05) !important;
    background: rgba(0,255,200,0.05) !important;
}
.stTextInput > div > div > input::placeholder {
    color: #3a4a5c !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.85rem !important;
}

/* ---------- Toggle ---------- */
.stToggle label span { color: #6b7b8d !important; }

/* ---------- Download button ---------- */
.stDownloadButton > button {
    background: rgba(0,255,200,0.04) !important;
    border: 1px solid rgba(0,255,200,0.1) !important;
    color: #4a5568 !important;
    border-radius: 10px;
    font-size: 0.8rem;
    font-family: 'JetBrains Mono', monospace;
}
.stDownloadButton > button:hover {
    background: rgba(0,255,200,0.08) !important;
    color: #00ffc8 !important;
    border-color: rgba(0,255,200,0.3) !important;
}

/* ---------- Divider ---------- */
hr { border-color: rgba(0,255,200,0.06) !important; }

/* ---------- Scrollbar ---------- */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #060a10; }
::-webkit-scrollbar-thumb { background: rgba(0,255,200,0.15); border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: rgba(0,255,200,0.3); }

/* ---------- Welcome card ---------- */
.welcome-container {
    animation: fadeSlideUp 0.5s ease-out;
}
.welcome-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
    gap: 0.7rem;
    margin-top: 1rem;
}
.topic-chip {
    background: rgba(0,255,200,0.03);
    border: 1px solid rgba(0,255,200,0.08);
    border-radius: 10px;
    padding: 0.7rem 0.9rem;
    text-align: center;
    transition: all 0.3s ease;
    cursor: default;
}
.topic-chip:hover {
    background: rgba(0,255,200,0.07);
    border-color: rgba(0,255,200,0.25);
    transform: translateY(-2px);
}
.topic-chip .chip-icon { font-size: 1.3rem; display: block; margin-bottom: 0.25rem; }
.topic-chip .chip-label {
    font-size: 0.72rem;
    color: #5a6a7c;
    font-family: 'JetBrains Mono', monospace;
    letter-spacing: 0.05em;
    text-transform: uppercase;
}

/* ---------- Footer ---------- */
.footer-bar {
    text-align: center;
    padding: 1.5rem 0 0.5rem;
    font-size: 0.7rem;
    color: #2a3a4c;
    font-family: 'JetBrains Mono', monospace;
    letter-spacing: 0.08em;
}
</style>
""", unsafe_allow_html=True)


# ============================================
# LOAD COLLEGE DATA FROM data.txt
# ============================================
@st.cache_data
def load_college_data():
    """Read the data.txt knowledge base file."""
    data_path = os.path.join(os.path.dirname(__file__), "data.txt")
    try:
        with open(data_path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return ""


# ============================================
# RULE-BASED RESPONSE ENGINE
# ============================================
def get_rule_response(query: str) -> str:
    """Return an answer using keyword matching against known topics."""
    q = query.lower().strip()

    # --- Courses ---
    if any(w in q for w in ["course", "program", "branch", "stream", "degree", "btech", "b.tech",
                            "mtech", "m.tech", "mba", "mca", "pharma", "pgdm"]):
        return (
            "📚 **Courses Offered at NIET:**\n\n"
            "**Undergraduate:**\n"
            "• B.Tech – CSE, IT, ECE, EEE, ME, CE, CSE (AI & ML), CSE (Data Science)\n"
            "• B.Pharma\n\n"
            "**Postgraduate:**\n"
            "• M.Tech – CSE, ECE, ME\n"
            "• MBA\n"
            "• MCA\n"
            "• M.Pharma\n"
            "• PGDM\n\n"
            "**Integrated:**\n"
            "• B.Tech + M.Tech\n"
            "• B.Tech + MBA"
        )

    # --- Fees ---
    if any(w in q for w in ["fee", "fees", "cost", "tuition", "expense", "price"]):
        return (
            "💰 **Approximate Fee Structure:**\n\n"
            "| Program | Total Fees |\n"
            "|---------|------------|\n"
            "| B.Tech | ₹6.10L – ₹6.46L (4 yrs) |\n"
            "| MCA | ₹2.37L – ₹3.28L (2 yrs) |\n"
            "| MBA | ₹2.67L – ₹3.28L (2 yrs) |\n"
            "| M.Tech | ₹1.5L – ₹2.0L (2 yrs) |\n"
            "| B.Pharma | ₹3.0L – ₹4.0L (4 yrs) |\n\n"
            "*Fees may vary — contact the admission office for latest details.*"
        )

    # --- Placements ---
    if any(w in q for w in ["placement", "package", "salary", "recruit", "job", "hire",
                            "lpa", "ctc", "company", "companies"]):
        return (
            "🏆 **Placement Highlights:**\n\n"
            "• **3100+** students placed\n"
            "• **Average Package:** 6 LPA\n"
            "• **Highest Package:** 44 LPA\n"
            "• **Placement Rate:** 85%+\n\n"
            "**Top Recruiters:** Microsoft, Amazon, TCS, Infosys, Wipro, HCL, "
            "Cognizant, Capgemini, Deloitte, Accenture, IBM, Flipkart, Paytm & more."
        )

    # --- Admission ---
    if any(w in q for w in ["admission", "admit", "apply", "application", "enroll",
                            "eligibility", "entrance", "jee", "counseling"]):
        return (
            "📝 **Admission Process:**\n\n"
            "1. Visit **https://www.niet.co.in** and fill the online application.\n"
            "2. Submit documents (10th & 12th marksheets, entrance scorecard, ID proof, photos).\n"
            "3. Admission via **JEE Main** (B.Tech), **GATE** (M.Tech), **CAT/MAT** (MBA), **UPCET** (MCA).\n"
            "4. Direct admission may be available on merit basis.\n"
            "5. Pay admission fee and confirm your seat.\n"
            "6. Attend counseling session as scheduled."
        )

    # --- Contact ---
    if any(w in q for w in ["contact", "phone", "call", "email", "mail", "helpline", "number"]):
        return (
            "📞 **Contact Information:**\n\n"
            "• **Phone:** +91-8448384611\n"
            "• **Email:** enquiry@niet.co.in\n"
            "• **Admission Helpline:** +91-8448384611\n"
            "• **Website:** https://www.niet.co.in"
        )

    # --- Location / Address ---
    if any(w in q for w in ["address", "location", "where", "map", "campus", "reach", "direction"]):
        return (
            "📍 **Campus Location:**\n\n"
            "**Noida Institute of Engineering and Technology (NIET)**\n"
            "19, Knowledge Park-II, Greater Noida,\n"
            "Uttar Pradesh – 201306, India\n\n"
            "The campus is well-connected by road and metro."
        )

    # --- Website ---
    if any(w in q for w in ["website", "site", "url", "link", "portal", "online"]):
        return (
            "🌐 **Official Website:**\n\n"
            "https://www.niet.co.in\n\n"
            "• Admissions: https://www.niet.co.in/admission\n"
            "• Placements: https://www.niet.co.in/placements"
        )

    # --- Timing ---
    if any(w in q for w in ["timing", "time", "hour", "schedule", "open", "close", "working"]):
        return (
            "🕐 **Campus Timings:**\n\n"
            "• **College Hours:** 8:30 AM – 4:30 PM (Mon–Sat)\n"
            "• **Office Hours:** 9:00 AM – 5:00 PM (Mon–Sat)\n"
            "• **Sunday:** Closed (except special events)"
        )

    # --- Library ---
    if any(w in q for w in ["library", "book", "reading", "study room"]):
        return (
            "📖 **Library Facilities:**\n\n"
            "• **Timings:** 8:00 AM – 8:00 PM (Mon–Sat)\n"
            "• 50,000+ books, journals & e-resources\n"
            "• Access to IEEE, Springer & other databases\n"
            "• Separate reading rooms for students & faculty"
        )

    # --- Hostel ---
    if any(w in q for w in ["hostel", "accommodation", "dorm", "room", "mess", "stay"]):
        return (
            "🏠 **Hostel Information:**\n\n"
            "• Separate hostels for boys and girls\n"
            "• **Hostel Fee:** ₹60,000 – ₹90,000 per year\n"
            "• **Amenities:** Wi-Fi, mess, 24/7 security, laundry, common rooms\n"
            "• Veg & non-veg mess options available\n"
            "• Wardens and medical facilities on campus"
        )

    # --- Scholarship ---
    if any(w in q for w in ["scholarship", "merit", "financial aid", "fee waiver", "concession"]):
        return (
            "🎖️ **Scholarships:**\n\n"
            "• Merit-based scholarships for top performers\n"
            "• Government scholarships (SC/ST/OBC)\n"
            "• Fee waivers and financial assistance\n"
            "• Sports scholarships for athletes"
        )

    # --- Facilities ---
    if any(w in q for w in ["facility", "facilities", "infrastructure", "lab", "sports",
                            "wifi", "transport", "bus", "cafeteria", "canteen"]):
        return (
            "🏫 **Campus Facilities:**\n\n"
            "• Smart classrooms with AV aids\n"
            "• Well-equipped laboratories\n"
            "• Sports complex (indoor & outdoor)\n"
            "• Auditorium & seminar halls\n"
            "• Cafeteria & food courts\n"
            "• Wi-Fi enabled campus\n"
            "• Medical / health center\n"
            "• Transport covering Greater Noida & nearby\n"
            "• Innovation & Incubation Center"
        )

    # --- About / General ---
    if any(w in q for w in ["about", "niet", "college", "overview", "introduction", "history"]):
        return (
            "🏛️ **About NIET:**\n\n"
            "Noida Institute of Engineering and Technology (NIET) is a premier "
            "engineering & management college in Greater Noida, UP. Approved by "
            "**AICTE**, affiliated to **AKTU Lucknow**, and **NBA accredited**, "
            "NIET is known for excellent academics, top placements, and modern infrastructure.\n\n"
            "📍 19, Knowledge Park-II, Greater Noida – 201306"
        )

    # --- Greeting ---
    if any(w in q for w in ["hello", "hi", "hey", "good morning", "good evening", "namaste"]):
        return (
            "👋 Hello! Welcome to the **NIET College Chatbot**.\n\n"
            "I can help you with:\n"
            "• Courses & Programs\n"
            "• Fee Structure\n"
            "• Placements & Packages\n"
            "• Admission Process\n"
            "• Contact Details\n"
            "• Campus Facilities\n\n"
            "Just type your question below! 😊"
        )

    # --- Thanks ---
    if any(w in q for w in ["thank", "thanks", "thank you", "thx"]):
        return "You're welcome! 😊 Feel free to ask anything else about NIET."

    # --- Bye ---
    if any(w in q for w in ["bye", "goodbye", "see you", "quit", "exit"]):
        return "Goodbye! 👋 Best of luck with your admission. Visit https://www.niet.co.in for more info."

    # --- Fallback ---
    return (
        "🤔 I'm not sure about that. I can help you with:\n\n"
        "• **Courses** – Programs offered at NIET\n"
        "• **Fees** – Fee structure details\n"
        "• **Placements** – Packages & recruiters\n"
        "• **Admission** – How to apply\n"
        "• **Contact** – Phone, email, website\n"
        "• **Hostel / Library / Facilities**\n\n"
        "Try asking about one of these topics!"
    )


# ============================================
# OPENAI-POWERED RESPONSE (OPTIONAL)
# ============================================
def get_ai_response(query: str, college_data: str, api_key: str) -> str:
    """Generate an answer using OpenAI with the college data as context."""
    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key)

        messages = [
            {
                "role": "system",
                "content": (
                    "You are a helpful chatbot for NIET (Noida Institute of Engineering and Technology), "
                    "Greater Noida. Answer student queries using ONLY the college information provided below. "
                    "Be friendly, concise, and use emojis. If the answer is not in the data, say so politely.\n\n"
                    f"--- COLLEGE DATA ---\n{college_data}\n--- END DATA ---"
                ),
            },
            {"role": "user", "content": query},
        ]

        with st.spinner("✨ Generating AI response..."):
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=messages,
                max_tokens=500,
                temperature=0.7,
            )
        return response.choices[0].message.content.strip()

    except Exception as e:
        return f"⚠️ AI mode error: {e}\n\nFalling back to rule-based answer:\n\n{get_rule_response(query)}"


# ============================================
# CHAT EXPORT HELPER
# ============================================
def export_chat(messages: list) -> str:
    """Convert chat history to a downloadable text format."""
    lines = ["NIET College Chatbot — Chat History", "=" * 45, ""]
    for msg in messages:
        role = "You" if msg["role"] == "user" else "Bot"
        lines.append(f"[{role}]  {msg['content']}")
        lines.append("")
    lines.append(f"Exported on {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    return "\n".join(lines)


# ============================================
# SIDEBAR
# ============================================
def render_sidebar():
    """Draw the sidebar with quick facts and settings."""
    with st.sidebar:
        st.markdown('<div style="text-align:center;margin-bottom:0.5rem;"><span style="font-size:1.8rem;">🎓</span></div>', unsafe_allow_html=True)
        st.markdown("## NIET // SYSTEM")

        facts = [
            ("🏛️ College", "Noida Institute of Engineering & Technology"),
            ("📍 Location", "Greater Noida, UP – 201306"),
            ("📚 Programs", "B.Tech, M.Tech, MBA, MCA, Pharma, PGDM"),
            ("🏆 Highest Pkg", "₹44 LPA"),
            ("📊 Avg Pkg", "₹6 LPA"),
            ("👥 Placed", "3 100+ students"),
            ("📞 Phone", "+91-8448384611"),
            ("🌐 Website", "niet.co.in"),
        ]

        for title, value in facts:
            st.markdown(
                f'<div class="fact-card"><h4>{title}</h4><p>{value}</p></div>',
                unsafe_allow_html=True,
            )

        st.divider()

        # --- AI mode toggle ---
        st.markdown("### ⚙️ Settings")
        ai_mode = st.toggle("🤖 Enable AI Mode (OpenAI)", value=False)
        api_key = ""
        if ai_mode:
            api_key = st.text_input("OpenAI API Key", type="password", placeholder="sk-...")
            st.caption("Your key is never stored. Used only during this session.")

        st.divider()

        # --- Action buttons ---
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🗑️ Clear Chat", use_container_width=True):
                st.session_state.messages = []
                st.rerun()
        with col2:
            if st.session_state.get("messages"):
                chat_text = export_chat(st.session_state.messages)
                st.download_button(
                    "💾 Export",
                    data=chat_text,
                    file_name="niet_chat.txt",
                    mime="text/plain",
                    use_container_width=True,
                )

        st.divider()
        st.markdown('<div class="footer-bar">[ NIET SYSTEM v2.0 ] — © 2026</div>', unsafe_allow_html=True)

    return ai_mode, api_key


# ============================================
# MAIN APP
# ============================================
def main():
    """Entry point — render UI and handle chat."""

    # Initialise session state
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # Load knowledge base
    college_data = load_college_data()

    # Sidebar (returns settings)
    ai_mode, api_key = render_sidebar()

    # ---------- Header ----------
    st.markdown(
        '<div class="title-card">'
        "<h1>🎓 NIET Greater Noida Chatbot</h1>"
        '<p>// intelligent campus assistant</p>'
        '<div class="status-bar"><span class="status-dot"></span> SYSTEM ONLINE — READY FOR QUERIES</div>'
        "</div>",
        unsafe_allow_html=True,
    )

    # ---------- Chat history ----------
    chat_container = st.container()
    with chat_container:
        if not st.session_state.messages:
            # Welcome message with topic grid
            st.markdown(
                '<div class="welcome-container">'
                '<div class="bot-bubble">'
                '👋 <strong>Welcome!</strong> I\'m the NIET intelligent campus assistant. '
                'Ask me anything about Noida Institute of Engineering and Technology.'
                '</div>'
                '<div class="welcome-grid">'
                '<div class="topic-chip"><span class="chip-icon">📚</span><span class="chip-label">Courses</span></div>'
                '<div class="topic-chip"><span class="chip-icon">💰</span><span class="chip-label">Fees</span></div>'
                '<div class="topic-chip"><span class="chip-icon">🏆</span><span class="chip-label">Placements</span></div>'
                '<div class="topic-chip"><span class="chip-icon">📝</span><span class="chip-label">Admission</span></div>'
                '<div class="topic-chip"><span class="chip-icon">🏠</span><span class="chip-label">Hostel</span></div>'
                '<div class="topic-chip"><span class="chip-icon">📞</span><span class="chip-label">Contact</span></div>'
                '</div>'
                '</div>',
                unsafe_allow_html=True,
            )
        else:
            for msg in st.session_state.messages:
                css_class = "user-bubble" if msg["role"] == "user" else "bot-bubble"
                st.markdown(
                    f'<div class="{css_class}">{msg["content"]}</div>',
                    unsafe_allow_html=True,
                )

    # ---------- Input area ----------
    with st.container():
        col_input, col_btn = st.columns([6, 1])
        with col_input:
            user_input = st.text_input(
                "Your question",
                placeholder="> Enter your query...",
                label_visibility="collapsed",
                key="user_input",
            )
        with col_btn:
            send_clicked = st.button("SEND ➤", use_container_width=True)

    # ---------- Process input ----------
    if send_clicked and user_input:
        # Save user message
        st.session_state.messages.append({"role": "user", "content": user_input})

        # Generate response
        if ai_mode and api_key:
            answer = get_ai_response(user_input, college_data, api_key)
        else:
            answer = get_rule_response(user_input)

        # Save bot message
        st.session_state.messages.append({"role": "assistant", "content": answer})

        # Refresh to show new messages
        st.rerun()


# ============================================
# RUN
# ============================================
if __name__ == "__main__":
    main()
