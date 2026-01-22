# Adaptive Energy-Aware CPU Scheduler

A web-based simulation system that compares FCFS (First-Come-First-Served) and Round Robin CPU scheduling algorithms based on energy consumption, and adaptively selects the most energy-efficient algorithm.

## Project Overview

- **Backend**: Python Flask server that performs scheduling and energy computation
- **Frontend**: HTML/CSS/JavaScript interface with Chart.js visualization
- **Communication**: RESTful APIs (JSON over HTTP)
- **Adaptive Decision**: Automatically selects the scheduler with lower energy consumption

## Architecture

```
User (Browser)
   ↓
Frontend (HTML/CSS/JS + Chart.js)
   ↓ HTTP POST /schedule
Backend (Flask + Python)
   ├── Generate workload
   ├── Run FCFS scheduler
   ├── Run Round Robin scheduler
   ├── Compute energy for both
   └── Select best algorithm
   ↓ JSON Response
Frontend displays results + chart
```

## Features

- **Process Generation**: Random workload generation with configurable parameters
- **Dual Scheduling**: Runs both FCFS and Round Robin algorithms
- **Energy Modeling**: 
  - FCFS: Active energy + idle energy
  - Round Robin: Active energy + idle energy + context switch overhead
- **Adaptive Selection**: Chooses algorithm with lower energy consumption
- **Visualization**: Bar chart comparing energy consumption
- **Interactive UI**: Real-time scheduling with visual feedback

## Installation

### Prerequisites

- Python 3.7 or higher
- Web browser (Chrome, Firefox, Edge, etc.)

### Setup

1. **Install Python dependencies:**

```bash
cd backend
pip install -r ../requirements.txt
```

Or install directly:

```bash
pip install flask flask-cors
```

## Running the Project

### Step 1: Start the Backend Server

```bash
cd backend
python app.py
```

The server will start on `http://127.0.0.1:5000`

### Step 2: Open the Frontend

**Option A: Direct file access**
- Open `frontend/index.html` in your web browser

**Option B: Using a simple HTTP server (recommended)**

```bash
cd frontend
python -m http.server 8000
```

Then open `http://127.0.0.1:8000` in your browser.

## Deployment to Vercel

### Prerequisites
- Vercel account (sign up at https://vercel.com)
- Vercel CLI installed: `npm i -g vercel`

### Steps to Deploy

1. **Install Vercel CLI** (if not already installed):
```bash
npm install -g vercel
```

2. **Login to Vercel**:
```bash
vercel login
```

3. **Deploy from project root**:
```bash
vercel
```

4. **Follow the prompts**:
   - Link to existing project? **No** (first time)
   - Project name: `adaptive-energy-scheduler` (or your choice)
   - Directory: `.` (current directory)
   - Override settings? **No**

5. **Production deployment**:
```bash
vercel --prod
```

### Vercel Configuration

The project includes:
- `vercel.json` - Configuration for serverless functions and routing
- `api/schedule.py` - Serverless function for the scheduling API
- `.vercelignore` - Files to exclude from deployment

### API Endpoints

After deployment, your API will be available at:
- `https://your-project.vercel.app/api/schedule`

## Usage

1. **Enter workload parameters:**
   - Number of Processes (default: 5)
   - Burst Time Min (default: 1)
   - Burst Time Max (default: 10)
   - Time Quantum for Round Robin (default: 2)

2. **Click "Run Scheduler"**

3. **View results:**
   - Energy consumption for FCFS and Round Robin
   - Selected scheduler (highlighted in green)
   - Energy comparison bar chart
   - Generated process table

## API Endpoints

### POST `/api/schedule`

Run adaptive scheduler with given parameters.

**Request Body:**
```json
{
  "num_processes": 5,
  "burst_min": 1,
  "burst_max": 10,
  "time_quantum": 2
}
```

**Response:**
```json
{
  "processes": [...],
  "fcfs_energy": 252.0,
  "rr_energy": 228.5,
  "selected": "Round Robin",
  "fcfs_schedule": [...],
  "rr_schedule": [...],
  "rr_timeline": [...]
}
```

## Project Structure

```
adaptive_energy_scheduler/
│
├── api/
│   └── schedule.py          # Vercel serverless function
│
├── backend/
│   ├── app.py               # Flask server (local dev)
│   ├── scheduler.py         # FCFS and Round Robin implementations
│   ├── adaptive_scheduler.py # Adaptive selection logic
│   └── energy_model.py     # Energy computation models
│
├── frontend/
│   ├── index.html           # Main HTML page
│   ├── style.css            # Styling
│   └── script.js            # Frontend logic and API calls
│
├── vercel.json              # Vercel configuration
├── requirements.txt         # Python dependencies
└── README.md                # This file
```

## Energy Model Details

### FCFS Energy Model
- **Active Energy**: `sum(burst_time) × base_power`
- **Idle Energy**: `idle_time × idle_power`
- **Total**: Active + Idle

### Round Robin Energy Model
- **Active Energy**: `active_time_units × active_power`
- **Idle Energy**: `idle_time_units × idle_power`
- **Context Switch Energy**: `context_switches × context_switch_cost`
- **Total**: Active + Idle + Context Switch

## Limitations

- Simulation-based energy model (not real hardware measurements)
- Single-user access
- Processes arrive at time 0 (simplified model)

## Future Enhancements

- Real-time workload monitoring
- Live CPU energy sensors integration
- Machine learning-based adaptive decisions
- Support for more scheduling algorithms (SJF, Priority, etc.)
- Gantt chart visualization for scheduling timeline

## Viva One-Liner

**"The frontend interacts with the backend through APIs to visualize adaptive scheduling decisions and energy comparisons in real time."**

## License

This project is created for educational purposes.

## Author

Created for academic project demonstration.
