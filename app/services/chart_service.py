
from io import BytesIO

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt


class ChartService:

    @staticmethod
    def generate_bar_chart(
        title: str,
        labels: list[str],
        values: list[float]
    ) -> BytesIO:

        fig, ax = plt.subplots(figsize=(10, 6))

        ax.bar(labels, values)

        ax.set_title(title)
        ax.set_xlabel("Categories")
        ax.set_ylabel("Values")

        ax.grid(axis="y", linestyle="--", alpha=0.5)

        fig.tight_layout()

        image_buffer = BytesIO()

        fig.savefig(
            image_buffer,
            format="png",
            dpi=100
        )

        image_buffer.seek(0)

        plt.close(fig)

        return image_buffer

    @staticmethod
    def generate_line_chart(
        title: str,
        labels: list[str],
        values: list[float]
    ) -> BytesIO:

        fig, ax = plt.subplots(figsize=(10, 6))

        ax.plot(
            labels,
            values,
            marker="o",
            linewidth=2
        )

        ax.set_title(title)
        ax.set_xlabel("Categories")
        ax.set_ylabel("Values")

        ax.grid(True, linestyle="--", alpha=0.5)

        fig.tight_layout()

        image_buffer = BytesIO()

        fig.savefig(
            image_buffer,
            format="png",
            dpi=100
        )

        image_buffer.seek(0)

        plt.close(fig)

        return image_buffer
