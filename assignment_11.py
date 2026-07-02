from shared_utils import read_int, read_int_list, detect_spikes, report_violations

n = read_int()
steps = read_int_list()

abnormal = detect_spikes(steps, window_size=5, multiplier=2)

report_violations(abnormal, no_violation_msg="no abnormal")
