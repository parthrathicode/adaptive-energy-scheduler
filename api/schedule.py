"""
Vercel serverless function for /api/schedule endpoint
"""
import sys
import os
import json

# Add backend directory to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'backend'))

from adaptive_scheduler import run_adaptive_scheduler

def handler(req):
    """
    Vercel serverless function handler
    req: Vercel request object with method, body, headers, etc.
    """
    # Handle CORS preflight
    if req.method == 'OPTIONS':
        return {
            'statusCode': 200,
            'headers': {
                'Access-Control-Allow-Origin': '*',
                'Access-Control-Allow-Methods': 'POST, OPTIONS',
                'Access-Control-Allow-Headers': 'Content-Type',
            },
            'body': ''
        }
    
    if req.method != 'POST':
        return {
            'statusCode': 405,
            'headers': {
                'Access-Control-Allow-Origin': '*',
                'Content-Type': 'application/json',
            },
            'body': json.dumps({'error': 'Method not allowed'})
        }
    
    try:
        # Get JSON data from request body
        body = req.body
        if isinstance(body, str):
            data = json.loads(body)
        elif body:
            data = body
        else:
            data = {}

        num_processes = int(data.get("num_processes", 5))
        burst_min = int(data.get("burst_min", 1))
        burst_max = int(data.get("burst_max", 10))
        time_quantum = int(data.get("time_quantum", 2))

        result = run_adaptive_scheduler(
            num_processes=num_processes,
            burst_min=burst_min,
            burst_max=burst_max,
            time_quantum=time_quantum,
        )

        response = {
            "processes": result["processes"],
            "fcfs_energy": result["fcfs"]["energy"],
            "rr_energy": result["rr"]["energy"],
            "selected": result["selected"],
            "fcfs_schedule": result["fcfs"]["schedule"],
            "rr_schedule": result["rr"]["schedule"],
            "rr_timeline": result["rr"]["timeline"],
        }

        return {
            'statusCode': 200,
            'headers': {
                'Access-Control-Allow-Origin': '*',
                'Content-Type': 'application/json',
            },
            'body': json.dumps(response)
        }
    except Exception as e:
        import traceback
        return {
            'statusCode': 500,
            'headers': {
                'Access-Control-Allow-Origin': '*',
                'Content-Type': 'application/json',
            },
            'body': json.dumps({'error': str(e), 'traceback': traceback.format_exc()})
        }
