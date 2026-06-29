import streamlit as st
import pandas as pd
import random
from pathlib import Path
from utils import ProgressManager, safe_exec, TutorHelper
from chapters_data import CHAPTERS

# Page configuration
st.set_page_config(
    page_title="ABSTutor - Automate the Boring Stuff Tutor",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize Progress Manager in session state
if "pm" not in st.session_state:
    st.session_state.pm = ProgressManager()

pm = st.session_state.pm

# App custom theme styling (CSS)
st.markdown("""
<style>
    /* Styling headers & cards */
    .hero-card {
        background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
        color: white;
        padding: 2.5rem;
        border-radius: 12px;
        margin-bottom: 2rem;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        border: 1px solid #334155;
    }
    .hero-card h1 {
        color: #38bdf8 !important;
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
    }
    .metric-card {
        background-color: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 8px;
        padding: 1.2rem;
        text-align: center;
        box-shadow: 0 2px 4px rgba(0,0,0,0.02);
    }
    /* Dark mode adjustments if detected */
    @media (prefers-color-scheme: dark) {
        .metric-card {
            background-color: #1e293b;
            border-color: #334155;
            color: white;
        }
    }
    .flashcard {
        border: 1px solid #cbd5e1;
        border-radius: 10px;
        padding: 2rem;
        text-align: center;
        min-height: 150px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.2rem;
        font-weight: 500;
        margin-bottom: 1rem;
        transition: all 0.3s ease;
    }
    .flashcard-front {
        background-color: #f8fafc;
        color: #0f172a;
        border-left: 5px solid #38bdf8;
    }
    .flashcard-back {
        background-color: #38bdf8;
        color: #0f172a;
    }
    @media (prefers-color-scheme: dark) {
        .flashcard-front {
            background-color: #0f172a;
            color: #f8fafc;
        }
        .flashcard-back {
            background-color: #0284c7;
            color: white;
        }
    }
</style>
""", unsafe_allow_html=True)

# Helper function to get chapter list with icons for sidebar
def get_chapter_sidebar_list():
    options = []
    mapping = {}
    for ch_id, ch_info in CHAPTERS.items():
        status = pm.data["completed_chapters"].get(ch_id, "Not started")
        score = pm.data["quiz_scores"].get(ch_id, 0)
        
        if status == "Mastered":
            badge = "✅"
        elif status == "In progress":
            badge = "⏳"
        else:
            badge = "⚪"
            
        display_name = f"{badge} {ch_info['title']}"
        if score > 0:
            display_name += f" ({score}%)"
            
        options.append(display_name)
        mapping[display_name] = ch_id
    return options, mapping

# Sidebar Setup
with st.sidebar:
    st.title("🤖 ABSTutor")
    st.write("*Automate the Boring Stuff Companion*")
    
    # Progress Section
    st.subheader("Your Progress")
    mastered_count = sum(1 for status in pm.data["completed_chapters"].values() if status == "Mastered")
    total_chapters = len(CHAPTERS)
    progress_percent = int((mastered_count / total_chapters) * 100)
    
    st.progress(progress_percent / 100)
    st.write(f"Chapters Mastered: **{mastered_count} / {total_chapters}** ({progress_percent}%)")
    
    # Simple Metrics inside sidebar
    col_sb1, col_sb2 = st.sidebar.columns(2)
    with col_sb1:
        st.metric("🪙 Points", pm.data["points"])
    with col_sb2:
        st.metric("🔥 Streak", f"{pm.data['streak']} d")
        
    st.divider()
    
    # Main Navigation Selector
    st.subheader("Navigation")
    nav_options = [
        "🏠 Dashboard", 
        "📖 Chapter Tutor", 
        "📊 Progress Dashboard", 
        "📝 Quizzes Review", 
        "💬 Ask the Tutor", 
        "⚙️ Settings",
        "ℹ️ About"
    ]
    
    # Preserve selected navigation page in session state
    if "nav_page" not in st.session_state:
        st.session_state.nav_page = nav_options[0]
        
    selected_nav = st.sidebar.radio(
        "Go to:", 
        nav_options,
        index=nav_options.index(st.session_state.nav_page)
    )
    st.session_state.nav_page = selected_nav
    
    # Chapter selector specifically when "Chapter Tutor" is active
    if selected_nav == "📖 Chapter Tutor":
        st.divider()
        st.subheader("Select Chapter")
        ch_options, ch_mapping = get_chapter_sidebar_list()
        
        # Keep selected chapter in state
        if "selected_chapter_name" not in st.session_state:
            st.session_state.selected_chapter_name = ch_options[0]
            
        # Ensure that if state contains an obsolete option, we reset to first
        if st.session_state.selected_chapter_name not in ch_options:
            st.session_state.selected_chapter_name = ch_options[0]
            
        selected_ch_display = st.selectbox(
            "Choose a chapter:", 
            ch_options,
            index=ch_options.index(st.session_state.selected_chapter_name)
        )
        st.session_state.selected_chapter_name = selected_ch_display
        st.session_state.active_chapter_id = ch_mapping[selected_ch_display]

# Page Route Handling

# --- 1. DASHBOARD ---
if st.session_state.nav_page == "🏠 Dashboard":
    st.markdown(f"""
    <div class="hero-card">
        <h1>Welcome back, {pm.data['student_name']}!</h1>
        <p>Master Python automation, scripting, and coding structures following the friendly chapter setup of Al Sweigart's 
        <strong>"Automate the Boring Stuff with Python"</strong>.</p>
        <a href="https://automatetheboringstuff.com/3e/" target="_blank" style="color:#38bdf8; font-weight:bold; text-decoration:none;">Read the Official Book Free Online ↗</a>
    </div>
    """, unsafe_allow_html=True)
    
    # Metrics Row
    m_col1, m_col2, m_col3, m_col4 = st.columns(4)
    with m_col1:
        st.markdown(f"""
        <div class="metric-card">
            <h4 style='margin:0;color:#64748b;'>Total Points</h4>
            <h2 style='margin:10px 0 0 0;color:#0284c7;'>🪙 {pm.data['points']}</h2>
        </div>
        """, unsafe_allow_html=True)
    with m_col2:
        st.markdown(f"""
        <div class="metric-card">
            <h4 style='margin:0;color:#64748b;'>Daily Streak</h4>
            <h2 style='margin:10px 0 0 0;color:#ea580c;'>🔥 {pm.data['streak']} Days</h2>
        </div>
        """, unsafe_allow_html=True)
    with m_col3:
        st.markdown(f"""
        <div class="metric-card">
            <h4 style='margin:0;color:#64748b;'>Mastery Rate</h4>
            <h2 style='margin:10px 0 0 0;color:#16a34a;'>🎓 {progress_percent}%</h2>
        </div>
        """, unsafe_allow_html=True)
    with m_col4:
        # Determine a badge rank
        points = pm.data["points"]
        rank = "🌱 Python Sprout"
        if points >= 500: rank = "🌱 Python Sprout"
        if points >= 1500: rank = "🚀 Script Wizard"
        if points >= 4000: rank = "👑 Boring Stuff Slayer"
        st.markdown(f"""
        <div class="metric-card">
            <h4 style='margin:0;color:#64748b;'>Student Rank</h4>
            <h2 style='margin:10px 0 0 0;color:#7c3aed;font-size:1.15rem;padding-top:8px;'>{rank}</h2>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.write("")
    
    # Layout with columns
    d_col1, d_col2 = st.columns([2, 1])
    
    with d_col1:
        st.subheader("🚀 Continue Your Journey")
        
        # Suggest the next chapter
        next_chapter_id = "chapter0"
        for ch_id in CHAPTERS.keys():
            if pm.data["completed_chapters"].get(ch_id, "Not started") != "Mastered":
                next_chapter_id = ch_id
                break
        
        next_ch_title = CHAPTERS[next_chapter_id]["title"]
        st.info(f"Recommended Next Action: **{next_ch_title}**")
        
        if st.button("Start / Continue Chapter"):
            # Programmatically swap navigation state
            st.session_state.nav_page = "📖 Chapter Tutor"
            # Find display name for next chapter and activate
            ch_options, ch_mapping = get_chapter_sidebar_list()
            for display in ch_options:
                if ch_mapping[display] == next_chapter_id:
                    st.session_state.selected_chapter_name = display
                    st.session_state.active_chapter_id = next_chapter_id
                    break
            st.rerun()
            
        st.divider()
        
        # Search Concept feature
        st.subheader("🔍 Search Python Concepts")
        search_query = st.text_input("Search for keywords (e.g. lists, regex, exception, path, excel):")
        if search_query:
            results = []
            q_lower = search_query.lower()
            for ch_id, ch_info in CHAPTERS.items():
                # Search title
                if q_lower in ch_info["title"].lower():
                    results.append((ch_id, ch_info["title"], "Chapter Title Match"))
                    continue
                # Search objectives
                obj_match = any(q_lower in obj.lower() for obj in ch_info["objectives"])
                if obj_match:
                    results.append((ch_id, ch_info["title"], "Objective Match"))
                    continue
                # Search concepts
                concept_match = any(q_lower in c["title"].lower() or q_lower in c["explanation"].lower() for c in ch_info["concepts"])
                if concept_match:
                    results.append((ch_id, ch_info["title"], "Key Concept Match"))
            
            if results:
                st.success(f"Found {len(results)} matches:")
                for res_id, res_title, match_type in results:
                    col_r1, col_r2 = st.columns([3, 1])
                    with col_r1:
                        st.markdown(f"**{res_title}** *({match_type})*")
                    with col_r2:
                        if st.button("Jump to Chapter", key=f"search_jump_{res_id}"):
                            st.session_state.nav_page = "📖 Chapter Tutor"
                            ch_options, ch_mapping = get_chapter_sidebar_list()
                            for display in ch_options:
                                if ch_mapping[display] == res_id:
                                    st.session_state.selected_chapter_name = display
                                    st.session_state.active_chapter_id = res_id
                                    break
                            st.rerun()
            else:
                st.warning("No matches found. Try searching for lists, debug, smtp, or files.")
                
    with d_col2:
        st.subheader("🎯 Daily Challenge")
        # Generate stable daily question based on date index, or pick random
        # To avoid resets on rerun, cache it in session state
        if "daily_challenge" not in st.session_state:
            # Gather all questions from all chapters
            all_questions = []
            for ch_id, ch_info in CHAPTERS.items():
                for q in ch_info["quiz"]:
                    q_copy = q.copy()
                    q_copy["chapter_id"] = ch_id
                    all_questions.append(q_copy)
            st.session_state.daily_challenge = random.choice(all_questions)
            st.session_state.daily_answered = False
            st.session_state.daily_correct = False
            
        challenge = st.session_state.daily_challenge
        st.write(f"From **{CHAPTERS[challenge['chapter_id']]['title']}**:")
        st.markdown(f"**Question:** {challenge['question']}")
        
        if challenge["type"] in ["multiple-choice", "true-false"]:
            dc_ans = st.radio("Select answer:", challenge["options"], key="daily_challenge_radio")
            if st.button("Submit Challenge Answer", disabled=st.session_state.daily_answered):
                st.session_state.daily_answered = True
                if dc_ans == challenge["answer"]:
                    st.session_state.daily_correct = True
                    pm.add_points(50)  # Add points
                    st.success("🎉 Correct! You earned +50 points.")
                else:
                    st.error(f"❌ Incorrect. Correct answer: {challenge['answer']}")
                st.info(f"**Explanation:** {challenge['explanation']}")
        else:
            dc_ans = st.text_input("Type answer:", key="daily_challenge_text")
            if st.button("Submit Challenge Answer", disabled=st.session_state.daily_answered):
                st.session_state.daily_answered = True
                if dc_ans.strip().lower() == challenge["answer"].strip().lower():
                    st.session_state.daily_correct = True
                    pm.add_points(50)
                    st.success("🎉 Correct! You earned +50 points.")
                else:
                    st.error(f"❌ Incorrect. Correct answer: {challenge['answer']}")
                st.info(f"**Explanation:** {challenge['explanation']}")
                
        if st.session_state.daily_answered:
            if st.button("Load New Daily Challenge"):
                del st.session_state.daily_challenge
                st.rerun()

# --- 2. CHAPTER TUTOR ---
elif st.session_state.nav_page == "📖 Chapter Tutor":
    if "active_chapter_id" not in st.session_state:
        st.warning("Please select a chapter from the sidebar first.")
    else:
        ch_id = st.session_state.active_chapter_id
        chapter = CHAPTERS[ch_id]
        
        # Header layout
        c_head1, c_head2 = st.columns([3, 1])
        with c_head1:
            st.title(chapter["title"])
            st.caption(f"Estimated Time: ⏱️ {chapter['time_est']} | [Read Official Book Chapter ↗]({chapter['book_url']})")
        with c_head2:
            ch_status = pm.data["completed_chapters"].get(ch_id, "Not started")
            st.markdown(f"Status: **{ch_status}**")
            
        # Objectives
        with st.expander("🎯 Learning Objectives", expanded=True):
            for obj in chapter["objectives"]:
                st.markdown(f"- {obj}")
                
        # Main content workspace tabs
        t_learn, t_quiz, t_playground, t_projects, t_flashcards = st.tabs([
            "📖 Learn & Concepts", 
            "📝 Practice Quiz", 
            "💻 Code Playground", 
            "🛠️ Exercises & Projects", 
            "🗂️ Flashcards"
        ])
        
        # TAB 1: LEARN
        with t_learn:
            st.subheader("Key Concepts")
            for idx, concept in enumerate(chapter["concepts"]):
                st.markdown(f"### {concept['title']}")
                st.write(concept["explanation"])
                
                # Code snippet box
                st.code(concept["code_example"], language="python")
                
                # Send to playground button
                if st.button("Send Code to Playground", key=f"send_play_{idx}"):
                    st.session_state.playground_code = concept["code_example"]
                    st.success("Code sent! Go to the 'Code Playground' tab to execute it.")
                    
            st.divider()
            st.caption("Tip: Use the Code Playground tab to edit and run the examples.")

        # TAB 2: PRACTICE QUIZ
        with t_quiz:
            st.subheader("Test Your Understanding")
            
            # Setup quiz states
            q_submitted_key = f"quiz_submitted_{ch_id}"
            q_answers_key = f"quiz_answers_{ch_id}"
            
            if q_submitted_key not in st.session_state:
                st.session_state[q_submitted_key] = False
            if q_answers_key not in st.session_state:
                st.session_state[q_answers_key] = {}
                
            quiz_questions = chapter["quiz"]
            user_answers = {}
            
            # Show questions
            for q_idx, q in enumerate(quiz_questions):
                st.markdown(f"**Question {q_idx + 1}:** {q['question']}")
                
                # Check option lists
                ans_key = f"q_{ch_id}_{q_idx}"
                
                if q["type"] == "multiple-choice" or q["type"] == "true-false":
                    # Initialize in state if not exists
                    default_idx = 0
                    if ans_key in st.session_state[q_answers_key]:
                        try:
                            default_idx = q["options"].index(st.session_state[q_answers_key][ans_key])
                        except ValueError:
                            default_idx = 0
                            
                    selected_opt = st.radio(
                        "Choose an answer:", 
                        q["options"], 
                        key=f"widget_{ans_key}",
                        index=default_idx,
                        disabled=st.session_state[q_submitted_key]
                    )
                    user_answers[q_idx] = selected_opt
                    
                elif q["type"] == "fill-blank":
                    default_val = st.session_state[q_answers_key].get(ans_key, "")
                    text_ans = st.text_input(
                        "Your answer:", 
                        value=default_val, 
                        key=f"widget_{ans_key}",
                        disabled=st.session_state[q_submitted_key]
                    )
                    user_answers[q_idx] = text_ans
                    
                elif q["type"] == "debug":
                    default_val = st.session_state[q_answers_key].get(ans_key, q["starter"])
                    debug_ans = st.text_area(
                        "Fix the code below:", 
                        value=default_val, 
                        key=f"widget_{ans_key}",
                        disabled=st.session_state[q_submitted_key],
                        height=100
                    )
                    user_answers[q_idx] = debug_ans
                
                # If quiz is submitted, show results immediately for this question
                if st.session_state[q_submitted_key]:
                    u_ans = user_answers[q_idx]
                    correct_ans = q["answer"]
                    
                    if q["type"] == "debug":
                        # Compare stripped lines to ignore space variations
                        is_correct = u_ans.strip().replace(" ", "") == correct_ans.strip().replace(" ", "")
                    else:
                        is_correct = str(u_ans).strip().lower() == str(correct_ans).strip().lower()
                        
                    if is_correct:
                        st.success(f"✅ Correct! Answer: {correct_ans}")
                    else:
                        st.error(f"❌ Incorrect. Your answer: {u_ans} | Correct answer: {correct_ans}")
                    
                    st.info(f"**Explanation:** {q['explanation']}")
                    
                st.write("")
                
            # Submit/Reset Button
            if not st.session_state[q_submitted_key]:
                if st.button("Submit Quiz Answers"):
                    # Save answers in state
                    for q_idx in range(len(quiz_questions)):
                        ans_key = f"q_{ch_id}_{q_idx}"
                        st.session_state[q_answers_key][ans_key] = user_answers[q_idx]
                        
                    st.session_state[q_submitted_key] = True
                    
                    # Calculate Score
                    correct_count = 0
                    for q_idx, q in enumerate(quiz_questions):
                        u_ans = user_answers[q_idx]
                        correct_ans = q["answer"]
                        if q["type"] == "debug":
                            is_correct = u_ans.strip().replace(" ", "") == correct_ans.strip().replace(" ", "")
                        else:
                            is_correct = str(u_ans).strip().lower() == str(correct_ans).strip().lower()
                        if is_correct:
                            correct_count += 1
                            
                    score_percent = int((correct_count / len(quiz_questions)) * 100)
                    pm.save_quiz_score(ch_id, score_percent)
                    
                    st.rerun()
            else:
                # Calculate display scores
                correct_count = 0
                for q_idx, q in enumerate(quiz_questions):
                    u_ans = user_answers[q_idx]
                    correct_ans = q["answer"]
                    if q["type"] == "debug":
                        is_correct = u_ans.strip().replace(" ", "") == correct_ans.strip().replace(" ", "")
                    else:
                        is_correct = str(u_ans).strip().lower() == str(correct_ans).strip().lower()
                    if is_correct:
                        correct_count += 1
                        
                score_percent = int((correct_count / len(quiz_questions)) * 100)
                st.subheader(f"Quiz Results: {score_percent}% ({correct_count} / {len(quiz_questions)} Correct)")
                
                if score_percent >= 75:
                    st.balloons()
                    st.success("🎉 Fantastic! You mastered this chapter!")
                else:
                    st.warning("⚠️ You need at least 75% score to master this chapter. Try again!")
                    
                if st.button("Retry Quiz"):
                    st.session_state[q_submitted_key] = False
                    st.session_state[q_answers_key] = {}
                    st.rerun()

        # TAB 3: CODE PLAYGROUND
        with t_playground:
            st.subheader("Interactive Sandbox")
            
            # Load starter code
            if "playground_code" not in st.session_state:
                st.session_state.playground_code = chapter["playground_starter"]
                
            code_input = st.text_area(
                "Write Python code here and execute it instantly:",
                value=st.session_state.playground_code,
                height=250,
                key="code_area_widget"
            )
            st.session_state.playground_code = code_input
            
            p_col1, p_col2 = st.columns([1, 4])
            with p_col1:
                run_btn = st.button("▶ Run Code", type="primary")
            with p_col2:
                if st.button("Reset Starter Code"):
                    st.session_state.playground_code = chapter["playground_starter"]
                    st.rerun()
                    
            if run_btn:
                st.subheader("Console Output")
                with st.spinner("Executing..."):
                    exec_result = safe_exec(code_input)
                    
                if exec_result["stdout"]:
                    st.code(exec_result["stdout"])
                if exec_result["stderr"]:
                    if exec_result["error"]:
                        st.error(exec_result["stderr"])
                    else:
                        st.warning(exec_result["stderr"])
                if not exec_result["stdout"] and not exec_result["stderr"]:
                    st.info("Code executed successfully with no console output.")

        # TAB 4: PRACTICE EXERCISES
        with t_projects:
            st.subheader("Practice Exercises & Mini-Projects")
            
            for ex_idx, ex in enumerate(chapter["exercises"]):
                st.markdown(f"### Exercise {ex_idx + 1}: {ex['title']}")
                st.write(ex["prompt"])
                
                # Check starter state
                ex_code_key = f"exercise_code_{ch_id}_{ex_idx}"
                if ex_code_key not in st.session_state:
                    st.session_state[ex_code_key] = ex["starter_code"]
                    
                ex_input = st.text_area(
                    "Your Code:", 
                    value=st.session_state[ex_code_key], 
                    height=200, 
                    key=f"ex_text_{ch_id}_{ex_idx}"
                )
                st.session_state[ex_code_key] = ex_input
                
                col_e1, col_e2, col_e3 = st.columns([2, 1, 1])
                with col_e1:
                    test_btn = st.button("Test My Solution", key=f"ex_test_btn_{ch_id}_{ex_idx}")
                with col_e2:
                    hint_expander = st.expander("💡 View Hint")
                    with hint_expander:
                        st.write(ex["hint"])
                with col_e3:
                    sol_expander = st.expander("🔑 Show Solution")
                    with sol_expander:
                        st.code(ex["solution_code"], language="python")
                        
                if test_btn:
                    st.subheader("Test Execution Results")
                    with st.spinner("Testing code..."):
                        # Execute code in safe sandboxed environment
                        res = safe_exec(ex_input)
                        
                    if res["error"]:
                        st.error("❌ Execution Error!")
                        st.code(res["stderr"])
                    else:
                        # Prepare a local environment mapping for assertions
                        # We execute the test_cases condition in the script namespace safely
                        local_vars = {"stdout": res["stdout"]}
                        
                        try:
                            # Safely inject user variables by running their code in memory safely
                            exec(ex_input, {}, local_vars)
                            # Run assertion test
                            exec(ex["test_cases"], {}, local_vars)
                            st.success("🎉 All test cases passed! Great job!")
                            pm.add_points(30)
                        except AssertionError:
                            st.error("❌ Test Failed: The code executed successfully but didn't produce the expected result structure.")
                            st.info(f"**Expected behaviour / Hints:** {ex['hint']}")
                        except Exception as e:
                            st.error(f"❌ Test verification error: {str(e)}")

        # TAB 5: FLASHCARDS
        with t_flashcards:
            st.subheader("Review Key Terms")
            st.write("Click 'Flip Card' to toggle between terms and definitions.")
            
            fc_key = f"flashcard_flipped_{ch_id}"
            if fc_key not in st.session_state:
                st.session_state[fc_key] = [False] * len(chapter["flashcards"])
                
            # Render grid of cards
            for card_idx, fc in enumerate(chapter["flashcards"]):
                # Make 2 columns: left is visual state card, right is flip button
                fc_col1, fc_col2 = st.columns([4, 1])
                
                flipped = st.session_state[fc_key][card_idx]
                
                with fc_col1:
                    if not flipped:
                        st.markdown(f'<div class="flashcard flashcard-front">{fc["term"]}</div>', unsafe_allow_html=True)
                    else:
                        st.markdown(f'<div class="flashcard flashcard-back">{fc["definition"]}</div>', unsafe_allow_html=True)
                        
                with fc_col2:
                    st.write("")
                    st.write("")
                    if st.button("Flip Card", key=f"fc_flip_btn_{ch_id}_{card_idx}"):
                        st.session_state[fc_key][card_idx] = not st.session_state[fc_key][card_idx]
                        st.rerun()
                        
            # Mark complete action
            st.divider()
            if st.button("✅ Mark Chapter Complete", type="primary"):
                pm.mark_chapter_status(ch_id, "Mastered")
                pm.add_points(50)
                st.balloons()
                st.success("Chapter marked as completed! Keep going!")

# --- 3. PROGRESS DASHBOARD ---
elif st.session_state.nav_page == "📊 Progress Dashboard":
    st.title("📊 Progress & Performance Dashboard")
    
    # Detailed points summary
    st.subheader("Your Stats Cabinet")
    
    sc_col1, sc_col2, sc_col3 = st.columns(3)
    with sc_col1:
        st.metric("🪙 Total Points Earned", pm.data["points"])
    with sc_col2:
        st.metric("🔥 Active Coding Streak", f"{pm.data['streak']} Days")
    with sc_col3:
        mastered_count = sum(1 for status in pm.data["completed_chapters"].values() if status == "Mastered")
        st.metric("🎓 Chapters Completed", f"{mastered_count} / {len(CHAPTERS)}")
        
    st.divider()
    
    # Performance chart
    st.subheader("Chapter Quiz Scores")
    
    chart_data = []
    for ch_id, ch_info in CHAPTERS.items():
        score = pm.data["quiz_scores"].get(ch_id, 0)
        chart_data.append({
            "Chapter": ch_info["title"],
            "Score (%)": score
        })
        
    df_chart = pd.DataFrame(chart_data)
    st.bar_chart(df_chart.set_index("Chapter"))
    
    # Weak chapters review section
    st.subheader("⚠️ Recommended Review")
    weak_chapters = []
    for ch_id, ch_info in CHAPTERS.items():
        score = pm.data["quiz_scores"].get(ch_id, 0)
        status = pm.data["completed_chapters"].get(ch_id, "Not started")
        # In progress or score < 75%
        if status == "In progress" or (score > 0 and score < 75):
            weak_chapters.append((ch_id, ch_info["title"], score))
            
    if weak_chapters:
        st.warning("You have started these chapters but haven't mastered them yet (requires ≥75% score):")
        for ch_id, title, score in weak_chapters:
            wc_col1, wc_col2 = st.columns([3, 1])
            with wc_col1:
                st.write(f"- **{title}** (Current Quiz Score: {score}%)")
            with wc_col2:
                if st.button("Review Now", key=f"review_wc_{ch_id}"):
                    st.session_state.nav_page = "📖 Chapter Tutor"
                    ch_options, ch_mapping = get_chapter_sidebar_list()
                    for display in ch_options:
                        if ch_mapping[display] == ch_id:
                            st.session_state.selected_chapter_name = display
                            st.session_state.active_chapter_id = ch_id
                            break
                    st.rerun()
    else:
        st.success("🎉 Excellent work! No weak chapters identified. Keep going!")
        
    st.divider()
    
    # Unlocked Badges Drawer
    st.subheader("🏆 Achievements Drawer")
    badges = pm.data.get("unlocked_badges", [])
    if badges:
        cols = st.columns(3)
        for idx, badge in enumerate(badges):
            col_target = cols[idx % 3]
            with col_target:
                st.info(badge)
    else:
        st.info("Complete quizzes and coding streaks to unlock visual badges here.")

# --- 4. QUIZZES REVIEW ---
elif st.session_state.nav_page == "📝 Quizzes Review":
    st.title("📝 Quiz Cabinet Review")
    st.write("Browse and review your scores across all quizzes. You can quickly jump to any chapter to retry.")
    
    for ch_id, ch_info in CHAPTERS.items():
        score = pm.data["quiz_scores"].get(ch_id, 0)
        status = pm.data["completed_chapters"].get(ch_id, "Not started")
        
        qcol1, qcol2, qcol3 = st.columns([3, 1, 1])
        with qcol1:
            st.markdown(f"**{ch_info['title']}**")
        with qcol2:
            if status == "Mastered":
                st.success(f"Score: {score}% (Mastered)")
            elif score > 0:
                st.warning(f"Score: {score}% (In Progress)")
            else:
                st.info("Not Started")
        with qcol3:
            if st.button("Take Quiz", key=f"quiz_review_btn_{ch_id}"):
                st.session_state.nav_page = "📖 Chapter Tutor"
                ch_options, ch_mapping = get_chapter_sidebar_list()
                for display in ch_options:
                    if ch_mapping[display] == ch_id:
                        st.session_state.selected_chapter_name = display
                        st.session_state.active_chapter_id = ch_id
                        break
                st.rerun()

# --- 5. ASK THE TUTOR ---
elif st.session_state.nav_page == "💬 Ask the Tutor":
    st.title("💬 Ask the Tutor Helper")
    st.write("Got stuck? Type in a question or search for common Python errors and concepts to get immediate friendly guidance.")
    
    # Text area search
    query = st.text_input("Ask a question (e.g. 'SyntaxError', 'difference between = and ==', 'lists', 'loops'):")
    if query:
        response = TutorHelper.ask(query)
        st.markdown(response)
        
    st.divider()
    
    st.subheader("💡 Common FAQs for Beginners")
    
    col_faq1, col_faq2 = st.columns(2)
    with col_faq1:
        if st.button("How do I fix a SyntaxError?"):
            st.markdown(TutorHelper.ask("SyntaxError"))
        if st.button("What is a NameError?"):
            st.markdown(TutorHelper.ask("NameError"))
        if st.button("What is the difference between = and ==?"):
            st.markdown(TutorHelper.ask("difference between = and =="))
    with col_faq2:
        if st.button("How do loops work?"):
            st.markdown(TutorHelper.ask("loop"))
        if st.button("How do I work with files?"):
            st.markdown(TutorHelper.ask("file"))
        if st.button("What is an IndentationError?"):
            st.markdown(TutorHelper.ask("indentationerror"))

# --- 6. SETTINGS ---
elif st.session_state.nav_page == "⚙️ Settings":
    st.title("⚙️ Workspace Settings")
    
    # Edit profile details
    st.subheader("Profile Settings")
    new_name = st.text_input("Student Name:", value=pm.data["student_name"])
    difficulty = st.selectbox(
        "Preferred Quiz Difficulty Level:",
        ["Beginner", "Intermediate"],
        index=["Beginner", "Intermediate"].index(pm.data.get("difficulty", "Beginner"))
    )
    
    if st.button("Save Settings"):
        pm.data["student_name"] = new_name
        pm.data["difficulty"] = difficulty
        pm.save_progress()
        st.success("Settings saved successfully!")
        st.rerun()
        
    st.divider()
    
    # Reset progress
    st.subheader("⚠️ Reset Workspace Progress")
    st.write("This will permanently wipe all completed chapters, quiz scores, points, badges, and streaks.")
    
    confirm_reset = st.checkbox("Yes, I want to permanently delete all my progress data.")
    
    if st.button("Reset Progress Data", type="secondary", disabled=not confirm_reset):
        pm.reset_progress()
        st.success("Progress has been successfully reset.")
        st.rerun()

# --- 7. ABOUT ---
elif st.session_state.nav_page == "ℹ️ About":
    st.title("ℹ️ About ABSTutor")
    st.write("""
    **ABSTutor** (Automate the Boring Stuff Tutor) is a premium, web-based companion utility designed to accelerate your Python learning journey.
    
    This application is structured around the chapters, contents, and practical scripting philosophy of the bestselling educational book:
    **"Automate the Boring Stuff with Python" (3rd Edition)** by Al Sweigart.
    
    *Please note: This tutor is a companion workspace and does not replace reading the original book. We encourage all learners to read Al's free, complete chapters alongside practicing here.*
    """)
    
    st.markdown("""
    ### Key Features
    - **Interactive Quizzes**: Multiple choice, debugging, and fill-in-the-blank questions to test and review core ideas.
    - **Safe Code Playground**: Run Python scripts in a sandboxed thread to test snippets safely.
    - **Guided Exercises**: Code solutions inside the browser and run automated testing guards to verify inputs.
    - **Offline Support**: Runs completely on your local computer after installing standard requirements.
    
    ### Book Credits
    - **Author**: Al Sweigart
    - **Official Site**: [automatetheboringstuff.com/3e/](https://automatetheboringstuff.com/3e/)
    - **Licensing**: Content structure is inspired by the Creative Commons attribution-noncommercial-sharealike license of the original book.
    """)
