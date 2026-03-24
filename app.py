import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(page_title="assignments!", layout="centered", initial_sidebar_state="auto")

# Initialize Session State
if 'classes' not in st.session_state:
    st.session_state.classes = {"General": []}
if 'active_class' not in st.session_state:
    st.session_state.active_class = "General"
if 'todos' not in st.session_state:
    st.session_state.todos = []
if 'bg_color' not in st.session_state:
    st.session_state.bg_color = "#0e1117"
if 'text_color' not in st.session_state:
    st.session_state.text_color = "#ffffff"

# --- CSS Theme Injection ---
dark_theme = f"""
<style>
    .stApp, header[data-testid="stHeader"] {{ background-color: {st.session_state.bg_color} !important; color: {st.session_state.text_color} !important; }}
    .stSelectbox label, .stTextInput label, .stNumberInput label, .stDateInput label {{ color: {st.session_state.text_color} !important; font-weight: 600; }}
    div[data-testid="stSidebar"], div[data-testid="stSidebar"] > div:first-child {{ background-color: {st.session_state.bg_color} !important; border-right: 1px solid rgba(255,255,255,0.1) !important; }}
    [data-testid="stSidebar"] * {{ color: {st.session_state.text_color} !important; }}
    [data-testid="stMetricValue"], h1, h2, h3, h4, h5, h6, p, label, .stMarkdown {{ color: {st.session_state.text_color} !important; }}
    hr {{ border-color: {st.session_state.text_color} !important; opacity: 0.2; margin-top: 10px; margin-bottom: 20px;}}
    
    /* Modern Aesthetic Cards */
    .custom-card {{
        background-color: rgba(255, 255, 255, 0.05);
        border-radius: 12px;
        padding: 24px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.3);
        margin-bottom: 24px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }}
    .custom-card:hover {{ transform: translateY(-3px); box-shadow: 0 8px 24px rgba(0,0,0,0.5); }}
    
    /* Mobile Responsiveness */
    @media (max-width: 768px) {{
        .custom-card {{ padding: 16px; margin-bottom: 16px; }}
        h1 {{ font-size: 2rem !important; margin-bottom: 10px !important; line-height: 1.2; text-align: center; }}
        div[data-testid="stMetricValue"] {{ font-size: 1.6rem !important; }}
        /* Ensure columns stack or shrink safely */
        [data-testid="column"] {{ width: 100% !important; flex: 1 1 100% !important; min-width: 100% !important; }}
    }}
</style>
"""

st.markdown(dark_theme, unsafe_allow_html=True)

# Main Title
st.markdown("<h1 style='text-align: center; margin-bottom: 30px;'>assignments!</h1>", unsafe_allow_html=True)

# --- SIDEBAR ---
with st.sidebar:
    st.header("classes!")
    
    # Class Selection Dashboard
    class_list = list(st.session_state.classes.keys())
    selected_class = st.selectbox("Active Class Folder", class_list, index=class_list.index(st.session_state.active_class))
    if selected_class != st.session_state.active_class:
        st.session_state.active_class = selected_class
        st.rerun()
    
    # Add new class folder
    with st.expander("+ create new class"):
        with st.form("new_class_form", clear_on_submit=True):
            new_class_name = st.text_input("Class Name")
            if st.form_submit_button("Create") and new_class_name:
                if new_class_name not in st.session_state.classes:
                    st.session_state.classes[new_class_name] = []
                    st.session_state.active_class = new_class_name
                    st.rerun()
                else:
                    st.error("Class already exists.")
                    
    st.markdown("---")
    st.header("add assignment")
    with st.form("add_assignment_form", clear_on_submit=True):
        name = st.text_input("Assignment Name")
        grade = st.number_input("Grade (%)", min_value=0.0, max_value=200.0, step=0.1, format="%.1f")
        weight = st.number_input("Weight (%)", min_value=0.0, max_value=100.0, step=0.1, format="%.1f")
        due_date = st.date_input("Due Date")
        
        if st.form_submit_button("Add to " + st.session_state.active_class):
            if not name:
                st.error("Please enter an assignment name.")
            elif weight <= 0:
                st.error("Weight must be > 0.")
            else:
                st.session_state.classes[st.session_state.active_class].append({
                    "Name": name,
                    "Grade (%)": grade,
                    "Weight (%)": weight,
                    "Due Date": due_date
                })
                st.success(f"Added to {st.session_state.active_class}!")

    st.markdown("---")
    st.header("to do list")
    with st.form("todo_form", clear_on_submit=True):
        todo_name = st.text_input("Pending Assignment")
        todo_due = st.date_input("Due Date", key="todo_due")
        
        if st.form_submit_button("Add Task"):
            if todo_name:
                st.session_state.todos.append({"Name": todo_name, "Due": todo_due})
                st.rerun()
            else:
                st.error("Please enter a task name.")
                
    if st.session_state.todos:
        st.subheader("Upcoming Tasks")
        for i, todo in enumerate(st.session_state.todos):
            is_overdue = todo["Due"] < date.today()
            color = "#fa5f5f" if is_overdue else "inherit"
            icon = "⚠️" if is_overdue else "📝"
            
            col1, col2 = st.columns([5, 1])
            with col1:
                st.markdown(f"<div style='color: {color}; font-weight: 500; margin-bottom: 10px;'>{icon} {todo['Name']}<br><span style='font-size: 0.8em; opacity: 0.7;'>Due: {todo['Due']}</span></div>", unsafe_allow_html=True)
            with col2:
                if st.button("x", key=f"del_todo_{i}"):
                    st.session_state.todos.pop(i)
                    st.rerun()

    st.markdown("---")
    st.header("⚙️ settings")
    bg_color = st.color_picker("background color", value=st.session_state.bg_color)
    text_color = st.color_picker("text color", value=st.session_state.text_color)
    if bg_color != st.session_state.bg_color or text_color != st.session_state.text_color:
        st.session_state.bg_color = bg_color
        st.session_state.text_color = text_color
        st.rerun()

# --- MAIN CONTENT ---
active_assignments = st.session_state.classes[st.session_state.active_class]

if not active_assignments:
    st.info(f"📁 The **{st.session_state.active_class}** folder is empty. Use the sidebar to add assignments for this class.")
else:
    df = pd.DataFrame(active_assignments)
    df['Due Date'] = pd.to_datetime(df['Due Date']).dt.strftime('%Y-%m-%d')
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        st.markdown(f"### 📋 {st.session_state.active_class} Assignments")
        st.dataframe(df, use_container_width=True)
        
    with col2:
        st.markdown("### 🛠️ Manage")
        delete_target = st.selectbox("Select to Delete", [a["Name"] for a in active_assignments], key="del_select")
        if st.button("Delete Selected"):
            st.session_state.classes[st.session_state.active_class] = [a for a in active_assignments if a["Name"] != delete_target]
            st.rerun()
        st.markdown(" ")
        if st.button("Clear Class Data", type="secondary"):
            st.session_state.classes[st.session_state.active_class] = []
            st.rerun()

    # Calculations
    total_weight = df["Weight (%)"].sum()

    if total_weight > 0:
        weighted_sum = (df["Grade (%)"] * df["Weight (%)"]).sum()
        current_average = weighted_sum / total_weight
        
        # Determine Color with vibrancy
        if current_average >= 90:
            avg_color = "#2bcf54"
        elif current_average >= 80:
            avg_color = "#36b2f5"
        elif current_average >= 70:
            avg_color = "#f5d142"
        else:
            avg_color = "#fa5f5f"

        st.markdown("<div class='custom-card'>", unsafe_allow_html=True)
        
        st.subheader("course status")
        st.write(f"**Total Course Weight Completed:** {min(total_weight, 100):.1f}%")
        st.progress(min(int(total_weight), 100))
        
        stat_col1, stat_col2 = st.columns(2)
        stat_col1.markdown(f"<span style='font-size: 1.1rem; opacity: 0.8;'><b>Current Average</b></span><br><h1 style='color: {avg_color}; margin-top: -5px;'>{current_average:.2f}%</h1>", unsafe_allow_html=True)
        stat_col2.metric("Total Weight So Far", f"{total_weight:.2f}%")
        
        if current_average < 70:
            st.error("⚠️ **Warning:** Your current average is below 70%. Focus on improving remaining assignments!")
            
        if total_weight > 100:
            st.warning("Total weight exceeds 100%. Please check your inputs.")
            
        st.markdown("</div>", unsafe_allow_html=True)
        
        # Prediction
        st.markdown("<div class='custom-card'>", unsafe_allow_html=True)
        st.subheader("🎯 Final Grade Predictor")
        remaining_weight = max(0, 100 - total_weight)
        
        if remaining_weight > 0:
            st.write(f"**Remaining Weight:** {remaining_weight:.2f}%")
            target_grade = st.slider("Target Final Grade (%)", 50, 100, 90, 1, key="target_grade")
            required_avg = (target_grade * 100 - weighted_sum) / remaining_weight
            
            if required_avg <= 100:
                st.info(f"To achieve a **{target_grade}%** overall, you need to average **{required_avg:.2f}%** on the remaining {remaining_weight:.2f}% weight.")
            else:
                st.error(f"To achieve a **{target_grade}%** overall, you would need to average **{required_avg:.2f}%** on the remaining assignments. (Requires Extra Credit)")
                
        else:
            st.success(f"🎉 All coursework is complete for {st.session_state.active_class}! Final grade: {current_average:.2f}%.")
            
        st.markdown("</div>", unsafe_allow_html=True)
