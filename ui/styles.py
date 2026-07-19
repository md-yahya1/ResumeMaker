"""Global Streamlit styling."""

import streamlit as st

from ui.app_state import STEP_LABELS, Step


def inject_styles() -> None:
    st.markdown(
        """
        <style>
            .block-container {
                padding-top: 1.5rem;
                padding-bottom: 3rem;
                max-width: 960px;
            }
            .rm-header {
                font-size: 2rem;
                font-weight: 700;
                color: #0f172a;
                margin-bottom: 0.25rem;
            }
            .rm-subtitle {
                color: #64748b;
                font-size: 1rem;
                margin-bottom: 1.5rem;
            }
            .rm-step-bar {
                display: flex;
                gap: 0.5rem;
                margin-bottom: 2rem;
                flex-wrap: wrap;
            }
            .rm-step {
                padding: 0.35rem 0.85rem;
                border-radius: 999px;
                font-size: 0.8rem;
                font-weight: 600;
                border: 1px solid #e2e8f0;
                color: #94a3b8;
                background: #f8fafc;
            }
            .rm-step-active {
                background: #4f46e5;
                color: white;
                border-color: #4f46e5;
            }
            .rm-step-done {
                background: #eef2ff;
                color: #4338ca;
                border-color: #c7d2fe;
            }
            .rm-card {
                border: 1px solid #e2e8f0;
                border-radius: 1rem;
                padding: 1.5rem;
                background: white;
                margin-bottom: 1rem;
            }
            div[data-testid="stExpander"] {
                border: 1px solid #e2e8f0;
                border-radius: 0.75rem;
                background: #fafafa;
            }
            div[data-testid="stSidebar"] {
                background-color: #f8fafc;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_step_indicator(current: Step, steps: list[Step]) -> None:
    parts = []
    for step in steps:
        label = STEP_LABELS[step]
        if step == current:
            parts.append(f'<span class="rm-step rm-step-active">{label}</span>')
        elif steps.index(step) < steps.index(current):
            parts.append(f'<span class="rm-step rm-step-done">{label}</span>')
        else:
            parts.append(f'<span class="rm-step">{label}</span>')
    st.markdown(f'<div class="rm-step-bar">{"".join(parts)}</div>', unsafe_allow_html=True)


def render_page_header(title: str, subtitle: str) -> None:
    st.markdown(f'<p class="rm-header">{title}</p>', unsafe_allow_html=True)
    st.markdown(f'<p class="rm-subtitle">{subtitle}</p>', unsafe_allow_html=True)
