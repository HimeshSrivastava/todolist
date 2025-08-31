import streamlit as st

st.title("📝 To-Do List App")

if "tasks" not in st.session_state:
    st.session_state["tasks"] = []

new_task = st.text_input("Enter a task:")
if st.button("Add Task"):
    if new_task.strip():
        st.session_state["tasks"].append({"task": new_task, "done": False})
        st.experimental_rerun()

st.subheader("Your Tasks:")
for i, t in enumerate(st.session_state["tasks"]):
    col1, col2, col3 = st.columns([6,1,1])
    with col1:
        st.checkbox(t["task"], value=t["done"], key=f"task_{i}", 
                    on_change=lambda i=i: st.session_state["tasks"][i].update({"done": not st.session_state["tasks"][i]["done"]}))
    with col2:
        if st.button("❌", key=f"del_{i}"):
            st.session_state["tasks"].pop(i)
            st.experimental_rerun()
    with col3:
        pass

if st.button("Clear All Tasks"):
    st.session_state["tasks"].clear()
    st.experimental_rerun()
