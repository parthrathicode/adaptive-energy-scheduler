def compute_energy_fcfs(schedule, base_power: float = 1.0, idle_power: float = 0.2):
    """
    Very simple energy model:
    - Active energy = sum(burst_time) * base_power
    - Idle energy   = total_idle_time * idle_power
    """
    if not schedule:
        return 0.0

    # Active time is simply sum of bursts
    total_burst = sum(p["burst_time"] for p in schedule)
    active_energy = total_burst * base_power

    # Idle time between processes (FCFS, arrival 0 => usually 0 idle)
    schedule_sorted = sorted(schedule, key=lambda p: p["start_time"])
    idle_time = 0
    for i in range(1, len(schedule_sorted)):
        gap = schedule_sorted[i]["start_time"] - schedule_sorted[i - 1]["completion_time"]
        if gap > 0:
            idle_time += gap

    idle_energy = idle_time * idle_power
    return active_energy + idle_energy


def compute_energy_rr(timeline, active_power: float = 1.2, idle_power: float = 0.2, context_switch_cost: float = 0.5):
    """
    Energy model for Round Robin:
    - Active energy = (# of time units CPU is running) * active_power
    - Idle energy   = (# of idle time units) * idle_power
    - Context switch energy = (# of pid changes) * context_switch_cost
    """
    if not timeline:
        return 0.0

    active_units = sum(1 for t in timeline if t["pid"] is not None)
    idle_units = sum(1 for t in timeline if t["pid"] is None)

    context_switches = 0
    last_pid = None
    for entry in timeline:
        pid = entry["pid"]
        if pid is not None and last_pid is not None and pid != last_pid:
            context_switches += 1
        last_pid = pid

    active_energy = active_units * active_power
    idle_energy = idle_units * idle_power
    cs_energy = context_switches * context_switch_cost

    return active_energy + idle_energy + cs_energy
