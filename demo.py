"""Illustrative routing for an educator-reviewed slope item."""

def next_step(correct, reasoning_clear, hinted):
    if not reasoning_clear:
        return "Ask for the reasoning; route unresolved ambiguity to an educator."
    if not correct:
        return "Probe the prerequisite and offer a targeted hint."
    if hinted:
        return "Record hinted success and offer a fresh unassisted item."
    return "Record independent evidence, resume the goal and schedule a retention check."


if __name__ == "__main__":
    for case in [
        ("Rise only", False, True, False),
        ("Correct after a hint", True, True, True),
        ("Correct on a fresh item", True, True, False),
        ("Answer with ambiguous reasoning", True, False, False),
    ]:
        label, correct, clear, hinted = case
        print(label, next_step(correct, clear, hinted), sep=" -> ")
