from graphviz import Digraph

dot = Digraph(comment="Main Job of the Week", format="png", engine="dot")

# Set graph attributes for vertical layout with enough height
dot.attr(size="7.5,10!")  # height bigger than width
dot.attr(rankdir="TB")    # Top to Bottom layout

# Main node centered at top
dot.node("A", "Main Job of the Week", shape="box", style="filled", color="gold")

# Create three vertical columns under main node using subgraphs and rank=same
with dot.subgraph() as s:
    s.attr(rank="same")  # Align horizontally at the same rank (row)
    s.node("B", "Cybersecurity Training", shape="box", style="filled", color="red")
    s.node("C", "Data Science with Python", shape="box", style="filled", color="pink")
    s.node("D", "Tools && Platforms", shape="box", style="filled", color="green")

dot.edge("A", "B")
dot.edge("A", "C")
dot.edge("A", "D")

# Cybersecurity subtopics vertically below B
with dot.subgraph(name="cluster_cyber") as c:
    c.attr(style="dashed")
    c.node("B1", "Kali Linux\nInstallation", shape="box", style="filled", color="lightgreen")
    c.node("B2", "SQL Injection", shape="box", style="filled", color="lightgreen")
    c.node("B3", "XSS & Session Hijacking", shape="box", style="filled", color="lightgreen")
    c.edge("B", "B1")
    c.edge("B1", "B2")
    c.edge("B2", "B3")

# Data Science subtopics vertically below C
with dot.subgraph(name="cluster_data") as d:
    d.attr(style="dashed")
    d.node("C1", "Pandas\nSeries, DataFrames", shape="box", style="filled", color="violet")
    d.node("C2", "Numpy\nArrays & Operations", shape="box", style="filled", color="violet")
    d.node("C3", "CSV Loading", shape="box", style="filled", color="violet")
    d.edge("C", "C1")
    d.edge("C1", "C2")
    d.edge("C2", "C3")

# Tools subtopics vertically below D
with dot.subgraph(name="cluster_tools") as t:
    t.attr(style="dashed")
    t.node("D1", "VirtualBox", shape="box", style="filled", color="skyblue")
    t.node("D2", "Burp Suite", shape="box", style="filled", color="skyblue")
    t.node("D3", "CSV Datasets", shape="box", style="filled", color="skyblue")
    t.node("D4", "Browser for XSS", shape="box", style="filled", color="skyblue")
    t.edge("D", "D1")
    t.edge("D1", "D2")
    t.edge("D2", "D3")
    t.edge("D3", "D4")

dot.render("main_job_vertical_diagram", format="png", cleanup=True)
print("✅ Vertical diagram generated as 'main_job_vertical_diagram.png'")
