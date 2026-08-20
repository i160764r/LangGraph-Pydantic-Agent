import streamlit as st
from dotenv import load_dotenv
from graph import app_graph
from schemas import State, RefundRequest

load_dotenv()

st.set_page_config(page_title="HITL Customer Support Dashboard", layout="wide")

st.title("🛡️ Human-in-the-Loop Customer Support Agent")
st.subheader("LangGraph + Streamlit Approval Dashboard")

if "thread_id" not in st.session_state:
    st.session_state.thread_id = "thread_1"

config = {"configurable": {"thread_id": st.session_state.thread_id}}

st.sidebar.header("Simulator Controls")

with st.sidebar.form("new_request_form"):
    customer_id = st.text_input("Customer ID", value="CUST-10492")
    amount = st.number_input("Refund Amount ($)", value=150.0, step=10.0)
    reason = st.text_area("Reason for Refund", value="Defective item received upon delivery.")
    submit_btn = st.form_submit_button("Submit Request to Agent")

if submit_btn:
    initial_state = State(
        messages=[{"role": "user", "content": f"Request refund of ${amount} for customer {customer_id}"}],
        pending_refund=RefundRequest(
            customer_id=customer_id,
            amount=amount,
            reason=reason
        ),
        status="pending_review"
    )
    
    app_graph.invoke(initial_state, config=config)
    st.sidebar.success("Request submitted to agent workflow!")

current_state = app_graph.get_state(config)

col1, col2 = st.columns([2, 1])

with col1:
    st.write("### Workflow Execution Logs")
    if current_state.values:
        st.json(current_state.values)
    else:
        st.info("No active workflow. Use the sidebar to initiate a request.")

with col2:
    st.write("### Human Approval Center")
    
    if current_state.next and "execute" in current_state.next:
        st.warning("⚠️ High-risk action requires human approval!")
        
        refund_details = current_state.values.get("pending_refund")
        if refund_details:
            st.markdown(f"**Customer ID:** `{refund_details.customer_id}`")
            st.markdown(f"**Amount Requested:** `${refund_details.amount:.2f}`")
            st.markdown(f"**Reason:** {refund_details.reason}")
            
            st.divider()
            
            btn_col1, btn_col2 = st.columns(2)
            
            with btn_col1:
                if st.button("✅ Approve Refund", use_container_width=True, type="primary"):
                    refund_details.approved = True
                    app_graph.update_state(config, {"pending_refund": refund_details})
                    app_graph.invoke(None, config=config)
                    st.rerun()
                    
            with btn_col2:
                if st.button("❌ Reject Refund", use_container_width=True):
                    refund_details.approved = False
                    app_graph.update_state(config, {"pending_refund": refund_details})
                    app_graph.invoke(None, config=config)
                    st.rerun()
    elif current_state.values and current_state.values.get("status") in ["completed_approved", "completed_rejected"]:
        status = current_state.values.get("status")
        if status == "completed_approved":
            st.success("🎉 Action Executed: Refund Approved and Processed.")
        else:
            st.error("🚫 Action Executed: Refund Rejected.")
    else:
        st.write("No pending actions awaiting approval.")
