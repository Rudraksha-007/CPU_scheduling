from gantt import GanttChart
# non-preemptive Priority
def npp(processes):
    time=0
    gantt=GanttChart()
    processes=sorted(processes,key=lambda x : x["arrival"])
    scheduled=[]
    while len(scheduled)<len(processes):
        ready=[p for p in processes if p["arrival"]<=time and p not in scheduled]
        # ready = sorted(ready, key=lambda x: x["priority"], reverse=True)
        
        process=min(ready,key=lambda x: x["priority"])
        start=max(time,process["arrival"])
        end=start+process["burst"]
        gantt.add_task(process["id"],start,end)
        
        time=end
        scheduled.append(process)
    return gantt

def pp(processes):
    for p in processes:
        p["remaining"] = p["burst"]
        p["completion"] = None
    
    time = 0
    completed = 0
    n = len(processes)
    timeline = []

    # 2. simulate
    while completed < n:
        eligible = [p for p in processes if p["arrival"] <= time and p["remaining"] > 0]

        if eligible:
            current = min(eligible, key=lambda p: p["priority"])
            current["remaining"] -= 1
            timeline.append((time, current["id"]))
            time += 1

            if current["remaining"] == 0:
                current["completion"] = time
                completed += 1
        else:
            timeline.append((time, None))
            time += 1

    # 3. compress timeline
    gantt_data =GanttChart()
    if timeline:
        start = 0
        current = timeline[0][1]
        for t, pid in timeline[1:] + [(time, None)]:
            if pid != current:
                if current is not None:
                    gantt_data.add_task(current, start, t)
                start = t
                current = pid

    return gantt_data

processes = [
    {"id": "A", "arrival": 0,  "burst": 5,  "priority": 2},
    {"id": "B", "arrival": 2,  "burst": 4,  "priority": 1},
    {"id": "C", "arrival": 4,  "burst": 1,  "priority": 5},
    {"id": "D", "arrival": 5,  "burst": 4,  "priority": 3},
    {"id": "E", "arrival": 6,  "burst": 2,  "priority": 4},
    {"id": "F", "arrival": 8,  "burst": 3,  "priority": 7},
]

# processes = [
#     {"id": "P1", "arrival": 0, "burst": 5},
#     {"id": "P2", "arrival": 2, "burst": 3},
#     {"id": "P3", "arrival": 4, "burst": 1},
# ]
gantt=pp(processes)
gantt.plot()