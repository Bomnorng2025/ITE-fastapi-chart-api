
from fastapi import APIRouter
from fastapi import HTTPException
from fastapi.responses import StreamingResponse

from app.schemas.chart import ChartRequest
from app.services.chart_service import ChartService

from fastapi.responses import HTMLResponse
from app.services.dashboard_service import DashboardService


router = APIRouter(
    prefix="/charts",
    tags=["Charts"]
)


@router.post("/bar")
def create_bar_chart(request: ChartRequest):

    try:

        image = ChartService.generate_bar_chart(
            title=request.title,
            labels=request.labels,
            values=request.values
        )

        return StreamingResponse(
            image,
            media_type="image/png",
            headers={
                "Content-Disposition": "inline; filename=bar-chart.png"
            }
        )

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Failed to generate bar chart: {str(e)}"
        )


@router.post("/line")
def create_line_chart(request: ChartRequest):

    try:

        image = ChartService.generate_line_chart(
            title=request.title,
            labels=request.labels,
            values=request.values
        )

        return StreamingResponse(
            image,
            media_type="image/png",
            headers={
                "Content-Disposition": "inline; filename=line-chart.png"
            }
        )

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Failed to generate line chart: {str(e)}"
        )



@router.get(
    "/dashboard",
    response_class=HTMLResponse
)
def get_dashboard():

    try:

        dashboard_html = DashboardService.generate_dashboard()

        return HTMLResponse(
            content=dashboard_html,
            status_code=200
        )

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Failed to generate dashboard: {str(e)}"
        )

