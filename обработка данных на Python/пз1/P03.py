def portal_clock(seconds: int) -> tuple[int, int, int, int]:
    SEC_IN_DAY = 86400
    SEC_IN_HOUR = 3600
    SEC_IN_MIN = 60

    days, remainder = divmod(seconds, SEC_IN_DAY)
    hours, remainder = divmod(remainder, SEC_IN_HOUR)
    minutes, seconds_out = divmod(remainder, SEC_IN_MIN)
    return (days, hours, minutes, seconds_out)
print(portal_clock(90061))
# (1, 1, 1, 1)
print(portal_clock(-1))
# (-1, 23, 59, 59)
print(portal_clock(0))
# (0, 0, 0, 0)
print(portal_clock(-86400))
# (-1, 0, 0, 0)