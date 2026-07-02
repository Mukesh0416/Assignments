from shared_utils import read_int

N = read_int()
vehicles = []

for i in range(N):
    vehicles.append(int(input(f"enter number of vehicles in lane {i+1} :")))

tot_veh = sum(vehicles)

g_time = []
for v in vehicles:
    g_time.append((v * 120) / tot_veh)

print(g_time)
