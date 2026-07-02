from shared_utils import read_int, read_int_list, detect_spikes, report_violations

n = read_int()
usage = read_int_list()

spikes = detect_spikes(usage, window_size=3, multiplier=2)

report_violations(spikes, no_violation_msg=" no spikes")
