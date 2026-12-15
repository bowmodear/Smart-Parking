ALLOWED_SLOTS = {"normal": "SL", "disabled": "R", "large": "L"}
MAX_TRIES = 10000


def degree(car, domains):
    # Count other unassigned cars that share at least one option.
    count = 0
    for other in domains:
        if other == car:
            continue
        for slot in domains[car]:
            if slot in domains[other]:
                count += 1
                break
    return count


def choose_car(domains):
    best = None
    for car in domains:
        if best is None or len(domains[car]) < len(domains[best]):
            best = car                     # MRV: fewest choices
        elif len(domains[car]) == len(domains[best]):
            if degree(car, domains) > degree(best, domains):
                best = car
    return best


def forward_check(domains, car, slot):
    remaining = {}
    for other in domains:
        if other == car:
            continue
        options = domains[other].copy()
        if slot in options:
            options.remove(slot)
        if not options:
            return None
        remaining[other] = options
    return remaining


def backtrack(domains, assigned, stats):
    if not domains:
        return assigned

    car = choose_car(domains)
    for slot in domains[car]:
        if stats["tries"] >= MAX_TRIES:
            raise RuntimeError("SEARCH LIMIT REACHED")
        stats["tries"] += 1
        assigned[car] = slot
        remaining = forward_check(domains, car, slot)
        if remaining is not None:
            result = backtrack(remaining, assigned, stats)
            if result is not None:
                return result

        del assigned[car]   # Undo this choice and try the next slot.
        stats["backtracks"] += 1
    return None


def assign_slots(cars, slots):
    stats = {"tries": 0, "backtracks": 0}
    if len(cars) > len(slots):
        return None, stats

    # Key = car number in arrival order. Value = list of legal positions.
    domains = {}
    for car in range(len(cars)):
        domains[car] = []
        for letter in ALLOWED_SLOTS[cars[car]]:
            for slot in slots:
                if slots[slot] == letter:
                    domains[car].append(slot)

    result = backtrack(domains, {}, stats)
    return result, stats
