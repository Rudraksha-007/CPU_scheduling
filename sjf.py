from gantt import GanttChart
import math
# nonpreemptive SJF:
def sjfv1(processes):
    time = 0
    gantt = GanttChart()
    # In the sorted list based on the arrival time of processes:
    processes=sorted(processes, key=lambda x: x["arrival"])
    scheduled=[]

    for p in processes:
        # which processes are actaully ready ?
        # they should be arrived and not previously scheduled.
        queue=[process for process in processes if process["arrival"]<=time and process not in scheduled]
        # O(N)
        # now i pick least BT process:
        BT=math.inf
        process={}
        for entry in queue:
            if entry["burst"]<BT:
                process=entry
                BT=entry["burst"]

        start=max(time,process["arrival"])
        end=start+process["burst"]
        gantt.add_task(process['id'],start,end)
        time=end
        scheduled.append(process)
    return gantt



def sjf(processes):
    pass

# processes = [
#     {"id": "P1", "arrival": 0, "burst": 5},
#     {"id": "P2", "arrival": 2, "burst": 4},
#     {"id": "P3", "arrival": 4, "burst": 1},
#     {"id": "P4", "arrival": 5, "burst": 4},
#     {"id": "P5", "arrival": 6, "burst": 2},
#     {"id": "P6", "arrival": 8, "burst": 3},
# ]

processes = [
    {"id": "P1", "arrival": 0, "burst": 5},
    {"id": "P2", "arrival": 2, "burst": 3},
    {"id": "P3", "arrival": 4, "burst": 1},
]
gantt = sjfv1(processes)
gantt.plot()