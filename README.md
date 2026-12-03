# FastAPI Chart API

A RESTful API built with **FastAPI** for generating charts and interactive data visualizations using Python.

## Features

- Generate Bar Charts as PNG images.
- Generate Line Charts as PNG images.
- Generate Interactive HTML Dashboards.
- Validate request data using Pydantic.
- Interactive API documentation using Swagger UI.
- Modular architecture using APIRouter.

## Tech Stack

- Python
- FastAPI
- Uvicorn
- Pydantic
- Matplotlib
- Plotly
- Pandas

## Project Structure

```text
fastapi-chart-api/
├── app/
│   ├── main.py
│   ├── routers/
│   │   └── charts.py
│   ├── schemas/
│   │   └── chart.py
│   └── services/
│       ├── chart_service.py
│       └── dashboard_service.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

### 1. Clone Repository

```bash
git clone https://github.com/Bomnorng2025/ITE-fastapi-chart-api.git
cd fastapi-chart-api
```

### 2. Create Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate Virtual Environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Linux / macOS:

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

## Run Application

```bash
uvicorn app.main:app --reload
```

Application URL:

```text
http://127.0.0.1:8000
```

Swagger Documentation:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Description | Response |
|---|---|---|---|
| POST | /charts/bar | Generate Bar Chart | PNG |
| POST | /charts/line | Generate Line Chart | PNG |
| GET | /charts/dashboard | Generate Interactive Dashboard | HTML |

## API Usage

### 1. Generate Bar Chart

**POST** `/charts/bar`

Request:

```json
{
  "title": "Monthly Sales",
  "labels": ["January", "February", "March"],
  "values": [100, 200, 300]
}
```

Response Content-Type:

```text
image/png
```

### 2. Generate Line Chart

**POST** `/charts/line`

Request:

```json
{
  "title": "Monthly Revenue",
  "labels": ["January", "February", "March"],
  "values": [1000, 2000, 3000]
}
```

Response Content-Type:

```text
image/png
```

### 3. Interactive Dashboard

**GET** `/charts/dashboard`

Returns an interactive HTML dashboard containing:

- Monthly Sales Bar Chart.
- Monthly Revenue Line Chart.
- Zoom and Pan controls.
- Interactive Hover information.

Response Content-Type:

```text
text/html
```

## Validation

The application validates:

- Required chart title.
- Non-empty labels.
- Non-empty values.
- Equal number of labels and values.

Invalid requests return HTTP 422.

## Error Handling

| Status Code | Description |
|---|---|
| 200 | Request successful |
| 422 | Validation error |
| 500 | Internal server error |

<!-- ## License
This project was developed for educational purposes. -->
