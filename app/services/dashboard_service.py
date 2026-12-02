
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots


class DashboardService:

    @staticmethod
    def generate_dashboard() -> str:

        # Sample Data
        months = [
            "January",
            "February",
            "March",
            "April",
            "May",
            "June"
        ]

        sales = [100, 200, 150, 300, 250, 400]

        revenue = [1000, 2500, 1800, 3500, 3000, 5000]

        # Create Dashboard Layout
        fig = make_subplots(
            rows=2,
            cols=1,
            subplot_titles=(
                "Monthly Sales",
                "Monthly Revenue"
            ),
            vertical_spacing=0.15
        )

        # Bar Chart
        fig.add_trace(
            go.Bar(
                x=months,
                y=sales,
                name="Sales",
                marker_color="royalblue"
            ),
            row=1,
            col=1
        )

        # Line Chart
        fig.add_trace(
            go.Scatter(
                x=months,
                y=revenue,
                mode="lines+markers",
                name="Revenue",
                line=dict(color="green", width=3)
            ),
            row=2,
            col=1
        )

        # Dashboard Layout
        fig.update_layout(
            title="Business Analytics Dashboard",
            height=800,
            template="plotly_white",
            showlegend=True
        )

        # Convert to HTML
        dashboard_html = fig.to_html(
            full_html=True,
            include_plotlyjs=True
        )

        return dashboard_html
