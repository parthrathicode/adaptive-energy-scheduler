import random
from copy import deepcopy


def generate_processes(num_processes: int, burst_min: int = 1, burst_max: int = 10):
    """
    Generate a simple synthetic workload.
    All processes arrive at time 0 for simplicity.
    """
    processes = []
    for pid in range(1, num_processes + 1):
        burst = random.randint(burst_min, burst_max)
        processes.append(
            {
                "pid": pid,
                "arrival_time": 0,
                "burst_time": burst,
            }
        )
    return processes


def fcfs_schedule(processes):
    """
    Non-preemptive FCFS scheduling.
    Returns list with computed times for each process.
    """
    procs = sorted(deepcopy(processes), key=lambda p: p["arrival_time"])
    current_time = 0
    schedule = []

    for p in procs:
        start_time = max(current_time, p["arrival_time"])
        completion_time = start_time + p["burst_time"]
        turnaround_time = completion_time - p["arrival_time"]
        waiting_time = start_time - p["arrival_time"]

        entry = {
            **p,
            "start_time": start_time,
            "completion_time": completion_time,
            "turnaround_time": turnaround_time,
            "waiting_time": waiting_time,
        }
        schedule.append(entry)
        current_time = completion_time

    return schedule


def rr_schedule(processes, time_quantum: int = 2):
    """
    Preemptive Round Robin scheduling.
    Returns a list of completed process stats and
    a timeline of execution for visualization.
    """
    procs = deepcopy(processes)
    # Remaining burst time
    remaining = {p["pid"]: p["burst_time"] for p in procs}
    arrival = {p["pid"]: p["arrival_time"] for p in procs}
    start_times = {}
    completion_times = {}
    timeline = []  # list of (time, pid) for each unit of time

    time = 0
    ready_queue = [p["pid"] for p in procs if p["arrival_time"] <= time]

    if not ready_queue:
        # If somehow first arrival > 0, jump to earliest arrival
        first_arrival = min(arrival.values())
        time = first_arrival
        ready_queue = [p["pid"] for p in procs if p["arrival_time"] <= time]

    while remaining:
        if not ready_queue:
            # CPU idle until next process arrives
            next_arrival = min(arrival[pid] for pid in remaining.keys())
            while time < next_arrival:
                timeline.append({"time": time, "pid": None})
                time += 1
            ready_queue = [pid for pid in remaining.keys() if arrival[pid] <= time]
            continue

        pid = ready_queue.pop(0)
        # First time this process gets CPU
        if pid not in start_times:
            start_times[pid] = time

        # Run for up to time_quantum or remaining burst
        run_for = min(time_quantum, remaining[pid])

        for _ in range(run_for):
            timeline.append({"time": time, "pid": pid})
            time += 1
            remaining[pid] -= 1

            # Add any newly arrived processes to the queue
            for new_pid in remaining.keys():
                if new_pid != pid and arrival[new_pid] == time and new_pid not in ready_queue:
                    ready_queue.append(new_pid)

        if remaining[pid] == 0:
            completion_times[pid] = time
            del remaining[pid]
        else:
            # Put the process back at the end of the queue
            ready_queue.append(pid)

    # Build schedule with waiting and turnaround
    stats = []
    for p in procs:
        pid = p["pid"]
        at = p["arrival_time"]
        ct = completion_times[pid]
        tat = ct - at
        # Waiting = turnaround - burst
        wt = tat - p["burst_time"]

        stats.append(
            {
                **p,
                "start_time": start_times[pid],
                "completion_time": ct,
                "turnaround_time": tat,
                "waiting_time": wt,
            }
        )

    # Sort by pid for consistency
    stats.sort(key=lambda x: x["pid"])
    return stats, timeline
