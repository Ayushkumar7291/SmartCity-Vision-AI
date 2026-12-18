import plotly.express as px


def vehicle_distribution_chart(counts):
    labels = list(counts.keys())
    values = list(counts.values())

    fig = px.pie(
        names=labels,
        values=values,
        title="Vehicle Distribution",
        hole=0.4
    )

    return fig


def traffic_density_chart(history):
    fig = px.line(
        history,
        x="time",
        y="vehicle_count",
        title="Traffic Volume Over Time",
        markers=True
    )

    return fig
