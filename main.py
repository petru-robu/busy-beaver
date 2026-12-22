from dataclasses import dataclass

@dataclass
class Machine:
    delta: dict
    start: str
    final: set    

def simulate(m, steps_limit = 10_000):
    curr_state, curr_pos = m.start, 0
    tape = {0: "0"}

    steps = 0
    while curr_state not in m.final:
        if steps > steps_limit:
            break

        if curr_pos not in tape:
            tape[curr_pos] = "0"
            
        next_state, write, direction = m.delta[
            (tape[curr_pos], curr_state)
        ]

        tape[curr_pos] = write
        if direction == "R":
            curr_pos += 1

        if direction == "L":
            curr_pos -= 1

        curr_state = next_state
        steps += 1

    return tape, steps, curr_state in m.final

def all_machines(keys, actions, i=0, delta=None):
    if delta is None:
        delta = {}

    if i == len(keys):
        yield dict(delta)
        return

    for action in actions:
        delta[keys[i]] = action
        yield from all_machines(keys, actions, i + 1, delta)

def search(n, steps_limit):
    alphabet = ["0", "1"]
    moves = ["L", "R"]
    states = list(range(n))
    
    actions = []
    for al in alphabet:
        for state in states + ["stop"]:
            for move in moves:
                actions.append((state, al, move))
    keys = []
    for al in alphabet:
        for state in states:
            keys.append((al, state))

    cnt = 0
    max_score = -1
    best_delta = None
    
    for delta in all_machines(keys, actions):
        m = Machine(delta, states[0], set({"stop"}))
        tape, steps, halted = simulate(m, steps_limit)

        score = sum(int(x) for x in tape.values())

        if halted:
            if score > max_score:
                max_score = score
                best_delta = m.delta.copy()
            # print(f'Machine {cnt} scored {score} in {steps} steps')
        cnt += 1
        print(f"Best machine is {best_delta} \nScore {max_score}")

def main():
    print("Running search...")
    search(3, 10_000)
    
if __name__ == '__main__':
    main()
