# Linux Server Monitoring System

## Overview

This project is a Linux server monitoring tool developed in Python. It collects real-time system metrics such as CPU usage, memory usage, disk usage, and system uptime, and exposes these metrics through RESTful APIs for easy remote monitoring and integration.

## Features

* Retrieves CPU usage percentage
* Monitors memory usage with detailed statistics
* Tracks disk usage including total, used, and free space
* Reports system uptime in seconds
* Provides REST API endpoints for accessing metrics
* Includes auto-generated API documentation with Swagger UI

## Technology Stack

* Python 3
* FastAPI (for building RESTful APIs)
* psutil (for system metrics collection)
* Uvicorn (ASGI server)

## Installation

1. Clone the repository:

   ```
   git clone https://github.com/i-osho/linux-monitoring
   cd linux-monitoring
   ```

2. Create and activate a virtual environment:

   ```
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install the dependencies:

   ```
   pip install -r requirements.txt
   ```

## Usage

Start the server by running:

```
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

Access the API documentation at:

```
http://localhost:8000/docs
```

### Available Endpoints

* `/metrics` — Returns all monitored metrics (CPU, memory, disk, uptime)
* `/metrics/cpu` — Returns current CPU usage percentage
* `/metrics/memory` — Returns detailed memory usage statistics
* `/metrics/disk` — Returns detailed disk usage statistics
* `/metrics/uptime` — Returns system uptime in seconds

## Project Structure

```
linux-monitoring/
│
├── app/
│   ├── main.py          # API endpoints
│   ├── monitor.py       # System metrics collection
│
├── requirements.txt     # Python dependencies
├── README.md            # Project documentation
