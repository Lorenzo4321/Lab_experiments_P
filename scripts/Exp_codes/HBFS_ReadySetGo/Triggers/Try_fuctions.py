import pylsl

wait_period = 3

timeout_end = pylsl.local_clock() + wait_period
while pylsl.local_clock() < timeout_end:
    if pylsl.local_clock() > timeout_end:
        break