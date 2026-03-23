class Process:
    def __init__(self, pid, arrival, burst):
        self.pid = pid
        self.arrival = arrival
        self.burst = burst # Cuanto necesita para ejecutarse completamente
        self.remaining = burst
        self.start_time = None
        self.finish_time = 0

def round_robin(processes, quantum):
    time = 0
    queue = []
    completed = []
    gantt = [] # Ejecucion

    processes.sort(key=lambda x: x.arrival)
    i = 0

    while len(completed) < len(processes):
        while i < len(processes) and processes[i].arrival <= time:
            queue.append(processes[i])
            i += 1

        if not queue:
            time += 1
            continue
        current = queue.pop(0)
        if current.start_time is None:
            current.start_time = time
        exec_time = min(quantum, current.remaining)
        gantt.append((current.pid, time, time + exec_time))
        time += exec_time
        current.remaining -= exec_time
        while i < len(processes) and processes[i].arrival <= time:
            queue.append(processes[i])
            i += 1
        if current.remaining > 0:
            queue.append(current)
        else:
            current.finish_time = time
            completed.append(current)
    return processes, gantt

def simulate():
    for row in tree.get_children():
        tree.delete(row)
    processes = []
    for i, (arrival_entry, burst_entry) in enumerate(entries):
        arrival = int(arrival_entry.get())
        burst = int(burst_entry.get())
        processes.append(Process(f"P{i+1}", arrival, burst))
    quantum = int(quantum_entry.get())
    completed, gantt = round_robin(processes, quantum)

    total_wait = 0
    total_turnaround = 0
    total_response = 0
    for p in completed:
        turnaround = p.finish_time - p.arrival
        wait = turnaround - p.burst
        response = p.start_time - p.arrival
        total_wait += wait
        total_turnaround += turnaround
        total_response += response
        tree.insert("", "end", values=(p.pid, wait, turnaround, response))
    
    n = len(completed)
    avg_wait_label.config(text=f"Average Waiting Time: {total_wait/n:.2f}")
    avg_turnaround_label.config(text=f"Average Turnaround Time: {total_turnaround/n:.2f}")
    avg_response_label.config(text=f"Average Response Time: {total_response/n:.2f}")

    gantt_text.delete("1.0", tk.END)
    for pid, start, end in gantt:
        gantt_text.insert(tk.END, f"{pid}: {start} - {end}\n")

if __name__ == "__main__":
    processes = [
    Process("P1", 0, 5),
    Process("P2", 1, 3),
    Process("P3", 2, 8),
    ]

    quantum = 2

    completed, gantt = round_robin(processes, quantum)

    for p in completed:
        turnaround = p.finish_time - p.arrival
        wait = turnaround - p.burst
        response = p.start_time - p.arrival
        print(f"{p.pid}:")
        print(f"Wait={wait}")
        print(f"Turnaround={turnaround}")
        print(f"Response={response}")

    print("\nGantt Chart:")
    for pid, start, end in gantt:
        print(f"{pid}: {start} - {end} ", end="")
    print()
