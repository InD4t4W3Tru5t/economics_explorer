"""Shared layout constants and helper functions."""
import plotly.graph_objects as go
import numpy as np

DARK = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(15,22,30,0.7)",
    font=dict(color="#e0e0e0"),
)
TEAL   = "#00c9a7"
ORANGE = "#ff6b35"
PURPLE = "#9b59b6"
YELLOW = "#f4c430"
RED    = "#e74c3c"
BLUE   = "#3498db"
GREEN  = "#2ecc71"

def fig_base(title="", height=400):
    fig = go.Figure()
    fig.update_layout(title=title, height=height, **DARK,
                      margin=dict(l=20,r=20,t=55,b=45))
    return fig
