import matplotlib.pyplot as plt

class GanttChart:
    def __init__(self):
        self.schedule = []  # list of tuples (process_id, start, finish)

    def add_task(self, process_id, start, finish):
        self.schedule.append((process_id, start, finish))

    def plot(self):
        fig, ax = plt.subplots()
        colors = {}
        color_palette = plt.cm.tab20.colors  # type: ignore 
        for i, (p, start, finish) in enumerate(self.schedule):
            # Assign a consistent color per process
            if p not in colors:
                colors[p] = color_palette[len(colors) % len(color_palette)]

            ax.barh(1, finish - start, left=start, color=colors[p], edgecolor="black")
            ax.text(start + (finish - start)/2, 1, p, ha="center", va="center", color="white", weight="bold")

        ax.set_xlabel("Time")
        ax.set_yticks([])
        ax.set_title("CPU Scheduling Gantt Chart")
        plt.show()
