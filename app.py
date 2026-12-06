import streamlit as st
from thinkbridge.db import init_db, create_challenge, get_challenges, submit_response, get_responses, get_stats
from thinkbridge.feedback import evaluate_response

st.set_page_config(page_title="ThinkBridge", page_icon="🧠", layout="wide")
init_db()

st.markdown("""
<style>
.block-container {padding-top: 2rem; max-width: 1180px;}
.hero {padding: 1.4rem 1.6rem; border-radius: 18px; background: linear-gradient(120deg,#102a43,#176b87); color: white; margin-bottom: 1rem;}
.hero h1 {color:white; margin:0;}
.hero p {color:#e4f1f5; margin:.4rem 0 0;}
.small-muted {color:#6b7280; font-size:.9rem;}
div[data-testid="stMetric"] {background:#f5f8fb; padding:14px; border-radius:12px;}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="hero"><h1>🧠 ThinkBridge</h1><p>Coaching without a conversation — structured challenges, independent thinking, actionable feedback.</p></div>', unsafe_allow_html=True)

with st.sidebar:
    st.title("ThinkBridge")
    role = st.radio("Choose your workspace", ["Learner", "Coach"])
    st.caption("Demo prototype • Data stored locally in SQLite")
    st.divider()
    st.caption("Privacy principle")
    st.write("Coach and learner do not message each other. Challenges and feedback are passed through the platform.")

if role == "Coach":
    st.header("Coach workspace")
    st.write("Create a structured challenge and review learner submissions without a direct conversation.")
    with st.form("challenge_form", clear_on_submit=True):
        title = st.text_input("Challenge title", placeholder="e.g., Diagnose falling customer retention")
        prompt = st.text_area("Challenge prompt", height=130, placeholder="Describe the situation and what the learner should think through...")
        skill = st.selectbox("Thinking skill", ["Problem solving", "Critical thinking", "Decision making", "Creativity", "Communication"])
        criteria = st.text_area("What should a strong answer consider?", value="Clear problem definition; evidence and assumptions; possible options; reasoned recommendation; next steps.")
        submitted = st.form_submit_button("Publish challenge", type="primary")
        if submitted:
            if title.strip() and prompt.strip():
                create_challenge(title.strip(), prompt.strip(), skill, criteria.strip())
                st.success("Challenge published for learners.")
            else:
                st.error("Please enter both a title and a challenge prompt.")

    st.divider()
    st.subheader("Published challenges")
    challenges = get_challenges()
    if not challenges:
        st.info("No challenges yet. Create your first challenge above.")
    for ch in challenges:
        with st.expander(f"{ch['title']} · {ch['skill']}"):
            st.write(ch["prompt"])
            st.caption(f"Success criteria: {ch['criteria']}")
            responses = get_responses(ch["id"])
            if responses:
                for r in responses:
                    st.markdown(f"**Learner:** {r['learner']}")
                    st.write(r["answer"])
                    c1, c2 = st.columns(2)
                    c1.metric("Reasoning score", f"{r['score']}/100")
                    c2.write(f"**Submitted:** {r['created_at']}")
                    st.info(r["feedback"])
                    st.caption(f"Improvement suggestion: {r['suggestion']}")
            else:
                st.caption("No learner submissions yet.")

else:
    st.header("Learner workspace")
    learner = st.text_input("Your display name", value="Learner 1", help="Use a consistent name to see your own history.")
    challenges = get_challenges()
    if not challenges:
        st.info("There are no published challenges yet. Switch to Coach workspace and create one.")
    else:
        options = {f"{c['title']} · {c['skill']}": c for c in challenges}
        selected_label = st.selectbox("Choose a challenge", list(options.keys()))
        ch = options[selected_label]
        st.subheader(ch["title"])
        st.write(ch["prompt"])
        st.caption(f"Thinking skill: {ch['skill']}")
        with st.form("response_form"):
            answer = st.text_area("Your response", height=220, placeholder="Explain your reasoning. Include what you know, what you are assuming, the options you considered, and why you chose your approach.")
            submit = st.form_submit_button("Submit for feedback", type="primary")
            if submit:
                if not learner.strip() or len(answer.strip()) < 30:
                    st.error("Enter your name and provide a response of at least 30 characters so it can be meaningfully reviewed.")
                else:
                    result = evaluate_response(answer, ch["criteria"])
                    submit_response(ch["id"], learner.strip(), answer.strip(), result)
                    st.success("Your response has been submitted. Feedback is ready below.")
                    st.session_state["latest_result"] = result
        if st.session_state.get("latest_result"):
            result = st.session_state["latest_result"]
            st.divider()
            st.subheader("Your feedback")
            st.metric("Reasoning score", f"{result['score']}/100")
            st.write(result["feedback"])
            st.markdown("**One thing to improve next time**")
            st.write(result["suggestion"])
            st.caption("This prototype uses a transparent rubric-based evaluator. Add an AI API key to enable generated feedback.")

    st.divider()
    st.subheader("Your learning history")
    if learner.strip():
        history = [r for r in get_responses() if r["learner"].lower() == learner.strip().lower()]
        if history:
            for r in history:
                st.markdown(f"**{r['title']}** — {r['score']}/100")
                st.caption(r["created_at"])
        else:
            st.caption("Your submitted challenges will appear here.")

st.divider()
a, b, c = st.columns(3)
stats = get_stats()
a.metric("Challenges", stats["challenges"])
b.metric("Submissions", stats["submissions"])
c.metric("Average score", f"{stats['average']}/100")
st.caption("Prototype note: This is a learning and coaching aid, not a clinical or mental-health assessment.")
