try:
    N = int(input())  # enter the number of lanes
    if N <= 0:
        raise ValueError("Number of lanes must be positive")
except ValueError as e:
    print(f"Invalid input for number of lanes: {e}")
    exit(1)

vehicles = []  # creating the empty list for storing number of vehicles

for i in range(N):  # iterating through the range of lanes
    try:
        count = int(input(f"enter number of vehicles in lane {i+1} :"))
        if count < 0:
            raise ValueError("Vehicle count cannot be negative")
        vehicles.append(count)
    except ValueError as e:
        print(f"Invalid input for lane {i+1}: {e}")
        exit(1)

tot_veh = sum(vehicles)  # summing up all the vehicles

if tot_veh == 0:
    print("Error: total vehicles is zero, cannot distribute green time")
    exit(1)

g_time = []  # green time
for v in vehicles:  # iterating through the list
    g_time.append((v * 120) / tot_veh)  # distributing the 120 sec in each lane respectively

print(g_time)
