data = [l.strip() for l in open('input.txt')][0]

sequence = 'roygbv'

def travel(program, start=0):
    pos = start
    for c in program:
        pos += (sequence.index(c) - pos - 1) % len(sequence) + 1
    return pos

print(travel(data))

def maximize(program):
    order = 'r' + sequence[:0:-1]
    return ''.join(c * program.count(c) for c in order)

print(travel(maximize(data)))