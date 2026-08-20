# 🛡️ LangGraph Human-in-the-Loop (HITL) Support Agent

A Human-in-the-Loop (HITL) customer support agent built with **LangGraph**, **Pydantic**, and **Streamlit**. This project demonstrates how to handle sensitive actions (such as high-value financial refunds) by pausing execution state until a human supervisor explicitly approves or rejects the action via an interactive dashboard.

---

## 🚀 Key Features

- **State Machine Architecture**: Built using `langgraph` to manage complex customer service workflows.
- **Human-in-the-Loop Interrupts**: Uses LangGraph checkpointers `MemorySaver`) and `interrupt_before` triggers to safely halt execution before taking high-risk actions.
- **Structured Data Validation**: Powered by `pydantic` schemas for typing payloads and graph states cleanly.
- **Interactive Approval UI**: Built with `streamlit` for real-time state inspection, logging, and human decision overrides.

---



## 🛠️ Project Structure

```text

├── [app.py](http://app.py)              # Streamlit frontend dashboard & HITL decision controls

├── [graph.py](http://graph.py)            # LangGraph state machine definition & interrupt setup

├── [schemas.py](http://schemas.py)          # Pydantic models for refund requests and graph state

├── requirements.txt    # Project dependencies

└── [README.md](http://README.md)           # Documentation
```

