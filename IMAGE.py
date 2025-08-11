from graphviz import Digraph

dot = Digraph(comment='Main Job of the Week', graph_attr={'size': '8.27,11.69!'})

# Main node
dot.node('A', 'Main Job of the Week')

# Subcategories
dot.node('B', 'Cybersecurity Training')
dot.node('C', 'Data Science with Python')
dot.node('D', 'Tools & Platforms')

# Connect main to subcategories
dot.edges(['AB', 'AC', 'AD'])

# Cybersecurity tasks
dot.node('B1', 'Kali Linux\nInstallation')
dot.node('B2', 'SQL Injection')
dot.node('B3', 'XSS & Session Hijacking')
dot.edge('B', 'B1')
dot.edge('B', 'B2')
dot.edge('B', 'B3')

# Data science tasks
dot.node('C1', 'Pandas\nSeries, DataFrames')
dot.node('C2', 'Numpy\nArrays & Operations')
dot.node('C3', 'CSV Loading')
dot.edge('C', 'C1')
dot.edge('C', 'C2')
dot.edge('C', 'C3')

# Tools
dot.node('D1', 'VirtualBox')
dot.node('D2', 'Burp Suite')
dot.node('D3', 'CSV Datasets')
dot.node('D4', 'Browser for XSS')
dot.edge('D', 'D1')
dot.edge('D', 'D2')
dot.edge('D', 'D3')
dot.edge('D', 'D4')

# Export to file
dot.render('diagram', format='png', cleanup=True)

print("✅ Diagram generated as diagram.png")
