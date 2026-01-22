from scheduler import generate_processes, fcfs_schedule, rr_schedule
from energy_model import compute_energy_fcfs, compute_energy_rr


def run_adaptive_scheduler(
    num_processes: int,
    burst_min: int = 1,
    burst_max: int = 10,
    time_quantum: int = 2,
):
    """
    High-level function:
    - Generate processes
    - Run FCFS and RR
    - Compute energy
    - Select best algorithm (lower energy)
    """
    processes = generate_processes(num_processes, burst_min, burst_max)

    fcfs_stats = fcfs_schedule(processes)
    rr_stats, rr_timeline = rr_schedule(processes, time_quantum=time_quantum)

    fcfs_energy = compute_energy_fcfs(fcfs_stats)
    rr_energy = compute_energy_rr(rr_timeline)

    if fcfs_energy <= rr_energy:
        selected = "FCFS"
    else:
        selected = "Round Robin"

    return {
        "processes": processes,
        "fcfs": {
            "schedule": fcfs_stats,
            "energy": fcfs_energy,
        },
        "rr": {
            "schedule": rr_stats,
            "timeline": rr_timeline,
            "energy": rr_energy,
        },
        "selected": selected,
    }
