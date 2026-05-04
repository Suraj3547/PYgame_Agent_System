from agents.navigator import navigate
from agents.generator import generate_code
from agents.reviewer import review_code
import streamlit as st

def improve_code(user_prompt):
    # 1. Navigation/Planning Phase
    with st.status("🧠 Planning game architecture...", expanded=True) as status:
        plan = navigate(user_prompt)
        st.write("Plan generated!")
        st.code(plan, language="markdown")
        
        # 2. Initial Generation
        status.update(label="🎨 Generating initial code...", state="running")
        full_prompt = f"Game Plan: {plan}\n\nUser Request: {user_prompt}"
        code = generate_code(full_prompt)
        
        # 3. Iterative Improvement
        for i in range(2):
            status.update(label=f"🔍 Reviewing code (Iteration {i+1})...", state="running")
            review = review_code(code)
            
            if "NO ERRORS" in review:
                st.write(f"Iteration {i+1}: No errors found! ✅")
                break
            
            st.write(f"Iteration {i+1}: Found issues. Fixing... 🛠️")
            status.update(label=f"🛠️ Fixing issues (Iteration {i+1})...", state="running")
            fix_prompt = f"Fix this PyGame code based on review:\n\nReview: {review}\n\nCode:\n{code}"
            code = generate_code(fix_prompt)
            
        status.update(label="✅ Optimization complete!", state="complete", expanded=False)

    return code