def parse_alert(line):
    s = line.split()
    if len(s) != 2:
        return None
    tag, raw = s
    if tag != "ALERT":
        return None
    try:
        value = int(raw)
    except ValueError:
        return None
    return value if value >= 0 else None


def first_alerts(lines, limit):
    if limit < 0:
        raise ValueError("Ойойой какой отрицательный генератор((")
    if limit == 0:
        return
    count = 0
    for line in lines:
        value = parse_alert(line)
        if value is not None and value >= 100:
            yield value
            count += 1
            if count == limit:
                return

source = iter([
 "INFO 999", "ALERT ???", "ALERT 80",
 "ALERT 140", "ALERT 210", "ALERT 999"
])
print(list(first_alerts(source, 2))) # [140, 210]
print(next(source)) # "ALERT 999"
print(parse_alert("ALERT 0")) # 0
print(parse_alert("ALERT -5")) # None
