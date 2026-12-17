"""Consistent Plotly charts."""
import plotly.express as px
import streamlit as st

COLORS = ["#5b8db8", "#d9a441", "#7fb8a4", "#c46b5e", "#9d8cc2", "#b5bec9"]


def show(fig):
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                      margin=dict(l=10, r=10, t=45, b=10), legend_title_text="")
    st.plotly_chart(fig, width="stretch")


def bar(data, x, y, title, horizontal=False):
    if horizontal:
        fig = px.bar(data, x=y, y=x, orientation="h", title=title, color_discrete_sequence=COLORS)
        fig.update_yaxes(autorange="reversed")
    else:
        fig = px.bar(data, x=x, y=y, title=title, color_discrete_sequence=COLORS)
    show(fig)


def line(data, x, y, title):
    show(px.line(data, x=x, y=y, title=title, markers=True, color_discrete_sequence=COLORS))


def donut(data, names, values, title):
    show(px.pie(data, names=names, values=values, title=title, hole=0.55,
                color_discrete_sequence=COLORS))
