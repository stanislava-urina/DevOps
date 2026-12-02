def raid_audit(alpha: set, beta: set, required: set) -> tuple[frozenset, frozenset, frozenset]:
    both = alpha | beta #объединение
    only_one = alpha ^ beta #сим. разность
    missing = required - both #разность
    return (frozenset(both), frozenset(only_one), frozenset(missing))