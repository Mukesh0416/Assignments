def green_times(vehicles, total_seconds=120):
    """Distribute total_seconds of green time proportionally across lanes."""
    tot_veh = sum(vehicles)
    return [(v * total_seconds) / tot_veh for v in vehicles]


if __name__ == "__main__":
    N = int(input())
    vehicles = []
    for i in range(N):
        vehicles.append(int(input(f"enter number of vehicles in lane {i+1} :")))
    print(green_times(vehicles))
