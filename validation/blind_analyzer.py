import json
import sys
from collections import deque


def analyze(plan):
    queues = plan["queues"]
    events = [event for queue in queues for event in queue]
    index = {event: i for i, event in enumerate(events)}
    source = len(events)
    sink = source + 1
    n = sink + 1
    weights = [0] * source
    page = plan["page_bytes"]
    for buf in plan["buffers"]:
        size = ((buf["bytes"] + page - 1) // page) * page
        weights[index[buf["alloc"]]] += size
        weights[index[buf["free"]]] -= size

    residual = [{} for _ in range(n)]

    def edge(u, v, capacity):
        residual[u][v] = residual[u].get(v, 0) + capacity
        residual[v].setdefault(u, 0)

    positive = sum(w for w in weights if w > 0)
    for i, w in enumerate(weights):
        if w > 0:
            edge(source, i, w)
        elif w < 0:
            edge(i, sink, -w)

    # Any optimum keeps each chosen event's prerequisites on its side
    # of the cut: a single broken prerequisite costs more than all gains.
    for queue in queues:
        for a, b in zip(queue, queue[1:]):
            edge(index[b], index[a], positive + 1)
    for a, b in plan["waits"]:
        edge(index[b], index[a], positive + 1)

    # Dinic's algorithm. The last BFS identifies a maximizing ideal.
    adjacency = [list(row) for row in residual]
    while True:
        level = [-1] * n
        level[source] = 0
        todo = deque([source])
        while todo:
            u = todo.popleft()
            for v, capacity in residual[u].items():
                if capacity and level[v] < 0:
                    level[v] = level[u] + 1
                    todo.append(v)
        if level[sink] < 0:
            break
        cursor = [0] * n

        def augment(u, amount):
            if u == sink:
                return amount
            while cursor[u] < len(adjacency[u]):
                v = adjacency[u][cursor[u]]
                capacity = residual[u][v]
                if capacity and level[v] == level[u] + 1:
                    pushed = augment(v, min(amount, capacity))
                    if pushed:
                        residual[u][v] -= pushed
                        residual[v][u] += pushed
                        return pushed
                cursor[u] += 1
            return 0

        while augment(source, positive):
            pass

    peak = plan["resident_bytes"] + sum(
        weight for i, weight in enumerate(weights) if level[i] >= 0
    )
    cut = [sum(level[index[event]] >= 0 for event in queue) for queue in queues]
    return {"peak_bytes": peak, "cut": cut}


if __name__ == "__main__":
    print(json.dumps(analyze(json.load(sys.stdin))))
