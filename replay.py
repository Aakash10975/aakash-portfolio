"""Run with python3 replay.py. Amounts are integer cents, all events synthetic."""
from collections import defaultdict

def reconcile(events):
    seen = {}
    totals = defaultdict(int)
    for event_id, day, amount in events:
        if event_id in seen:
            if seen[event_id] != (day, amount):
                raise ValueError(f"Conflicting payload for {event_id}")
            continue
        seen[event_id] = day, amount
        totals[day] += amount
    return dict(totals)

if __name__ == "__main__":
    batch = [('a', 'Monday', 10000), ('b', 'Tuesday', 6000),
             ('a', 'Monday', 10000), ('c', 'Monday', -2000)]
    expected = {'Monday': 8000, 'Tuesday': 6000}
    assert reconcile(batch) == reconcile(batch * 2) == reconcile(reversed(batch)) == expected
    try:
        reconcile(batch + [('a', 'Monday', 999)])
    except ValueError:
        print("Conflicting duplicate rejected")
    else:
        raise AssertionError("Expected a conflict")
    print(reconcile(batch))
