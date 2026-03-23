from random import randint
from algorithm import Process, round_robin
from typing import List
from time import sleep
from art import tprint

processes: List[Process] = []

def clear_term():
    print("\033[2J\033[H", end="")
    print("\n")

def add_process(i:int):
    pid = input(f"Designa un pid para el proceso [Default: P{i}] \n> ")
    if pid == "": pid = f"P{i}";

    try:
        arrival = int(input(f"Designa un arrival para el proceso [Default: {i}] \n> "))
    except ValueError:
        arrival = i;

    try:
        burst = int(input("Designa un burst para el proceso [Default: Random] \n> "))
    except ValueError:
        burst = randint(0, 10)

    processes.append(Process(pid, arrival, burst))

print("Bienvenido al alrgoritmo de gestión de procesos Round Robin \npresiona ENTER para empezar\n")
x = input("> ")
clear_term()

if x == "":
    i = 0
    flag_continue = ""
    
    print("Vamos a añadir procesos, añade tu primer proceso\n")

    while flag_continue.lower() != "si":    
        add_process(i)
        i += 1
        flag_continue = input("Haz terminado de añadir procesos? [Si, No] \n> ")
        clear_term()

    print("Vamos a empezar con la simulación en 3...")
    sleep(1)
    print("2...")
    sleep(1)
    print("1...")
    sleep(1)
    clear_term()

    completed, gantt = round_robin(processes, 2)

    tprint("Resultados")
    print("\n")

    for p in completed:
        turnaround = p.finish_time - p.arrival
        wait = turnaround - p.burst
        response = p.start_time - p.arrival
        print(f"PROCESO = {p.pid}")
        print(f"Wait = {wait}")
        print(f"Turnaround = {turnaround}")
        print(f"Response = {response}")
        print("\n")

    tprint("Gantt Chart")
    for pid, start, end in gantt:
        print(f"{pid}: {start} - {end}\n", end="")
    input()
else:
    print("Adiós usuario")
    raise SystemExit(1)