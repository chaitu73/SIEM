import networkx as nx
import matplotlib.pyplot as plt


# -------------------------------------------------
# BUILD THREAT GRAPH
# -------------------------------------------------
def build_threat_graph(match: dict):

    G = nx.Graph()

    log = match.get("log", {})
    matched_iocs = match.get("matched_iocs", [])

    src_ip = log.get("src_ip")
    event_type = log.get("event_type", "event")

    # Add source IP node
    if src_ip:
        G.add_node(src_ip, node_type="source")

    # Add event node
    event_node = f"Event: {event_type}"
    G.add_node(event_node, node_type="event")

    if src_ip:
        G.add_edge(src_ip, event_node)

    # Add IOC nodes
    for ioc in matched_iocs:
        value = ioc.get("value")
        ioc_type = ioc.get("type", "ioc")

        if value:
            G.add_node(value, node_type=ioc_type)

            if src_ip:
                G.add_edge(src_ip, value)

            G.add_edge(event_node, value)

    return G


# -------------------------------------------------
# RENDER GRAPH
# -------------------------------------------------
def render_graph(G):

    if len(G.nodes) == 0:
        return None

    pos = nx.spring_layout(G, seed=42)

    colors = []

    for node in G.nodes(data=True):
        node_type = node[1].get("node_type")

        if node_type == "source":
            colors.append("green")
        elif node_type == "ip":
            colors.append("red")
        elif node_type == "domain":
            colors.append("orange")
        elif node_type == "hash":
            colors.append("blue")
        elif node_type == "event":
            colors.append("purple")
        else:
            colors.append("gray")

    fig, ax = plt.subplots(figsize=(8, 6))

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_color=colors,
        node_size=2500,
        font_size=8,
        ax=ax
    )

    return fig
