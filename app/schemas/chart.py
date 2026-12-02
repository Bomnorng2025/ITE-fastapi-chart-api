
from pydantic import BaseModel, Field, model_validator


class ChartRequest(BaseModel):

    title: str = Field(
        min_length=1,
        max_length=100,
        description="Chart title"
    )

    labels: list[str] = Field(
        min_length=1,
        description="Chart labels"
    )

    values: list[float] = Field(
        min_length=1,
        description="Chart values"
    )

    @model_validator(mode="after")
    def validate_chart_data(self):

        if len(self.labels) != len(self.values):
            raise ValueError(
                "Labels and values must have the same length"
            )

        if any(not label.strip() for label in self.labels):
            raise ValueError(
                "Labels cannot contain empty values"
            )

        return self


class ChartResponse(BaseModel):
    message: str
    chart_type: str
    filename: str
