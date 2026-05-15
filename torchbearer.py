"""
CS 460 – Algorithms: Final Programming Assignment
The Torchbearer

Student Name: Abdullahi Abdirahman
Student ID:   132839561

INSTRUCTIONS
------------
- Implement every function marked TODO.
- Do not change any function signature.
- Do not remove or rename required functions.
- You may add helper functions.
- Variable names in your code must match what you define in README Part 5a.
- The pruning safety comment inside _explore() is graded. Do not skip it.

Submit this file as: torchbearer.py
"""

import heapq


# =============================================================================
# PART 1
# =============================================================================

def explain_problem():
    """
    Returns
    -------
    str
        Your Part 1 README answers, written as a string.
        Must match what you wrote in README Part 1.

    """
    return"""
        - Why a single shortest-path run from S is not enough:
          A single Dijkstra run from S only gives the cheapest cost from the entrance
          to every node; it says nothing about which relic chamber should be visited first or last.
        - What decision remains after all inter-location costs are known:
          We still must decide *the order* in which to visit the k relic chambers—different
          sequences yield different total fuel costs.
        - Why this requires a search over orders (one sentence):
          Different relic-visit sequences can collect the same relics but incur different
          total fuel, so the algorithm must search the space of possible orders to find
          the minimum.
    """


# =============================================================================
# PART 2
# =============================================================================

def select_sources(spawn, relics, exit_node):
    """
    Parameters
    ----------
    spawn : node
    relics : list[node]
    exit_node : node

    Returns
    -------
    list[node]
        No duplicates. Order does not matter.

    TODO
    """
    src = set()
    src.add(spawn) # Starting with S
    for r in relics:
        src.add(r)  # Add the relics
    return list(src)


def run_dijkstra(graph, source):
    """
    Parameters
    ----------
    graph : dict[node, list[tuple[node, int]]]
        graph[u] = [(v, cost), ...]. All costs are nonnegative integers.
    source : node

    Returns
    -------
    dict[node, float]
        Minimum cost from source to every node in graph.
        Unreachable nodes map to float('inf').

    TODO
    """
    dist = {v: float('inf') for v in graph}
    dist[source] = 0


    pq = [(0, source)]
    visited = set()

    while pq:
        cost_u, u = heapq.heappop(pq)

        # Skip it if completed
        if u in visited:
            continue
        visited.add(u)

        # Relax neighbors
        for v, w in graph.get(u, []):
            new_cost = cost_u + w
            if new_cost < dist[v]:
                dist[v] = new_cost
                heapq.heappush(pq, (new_cost, v))

    return dist


def precompute_distances(graph, spawn, relics, exit_node):
    """
    Parameters
    ----------
    graph : dict[node, list[tuple[node, int]]]
    spawn : node
    relics : list[node]
    exit_node : node

    Returns
    -------
    dict[node, dict[node, float]]
        Nested structure supporting dist_table[u][v] lookups
        for every source u your design requires.

    TODO
    """
    # outer key = source and inner key = destination
    dist_table = {}
    for src in select_sources(spawn, relics, exit_node):
        dist_table[src] = run_dijkstra(graph, src)

    return dist_table


# =============================================================================
# PART 3
# =============================================================================

def dijkstra_invariant_check():
    """
    Returns
    -------
    str
        Your Part 3 README answers, written as a string.
        Must match what you wrote in README Part 3.

    TODO
    """
    return """
- **For nodes already finalized (in S):**
Once a vertex is removed from the priority queue and placed in visited its current cost equals the true minimum distance and that value is permanent

- **For nodes not yet finalized (not in S):**
The cost stored for any remaining vertex is only the best estimate found via paths whose path were finalized and that means it could change

- **Initialization : why the invariant holds before iteration 1:**
At the start dist[source] is set to 0 and every other dist value is inf and S is empty so the invariant is true for all vertices.

- **Maintenance : why finalizing the min-dist node is always correct:**
Because edge weights are nonnegative and no future path through unvisited nodes can produce a shorter route to it so it is safe to finalize.

- **Termination : what the invariant guarantees when the algorithm ends:**
When the queue is empty every reachable node has been finalized, so every dist[v] holds the true shortest path cost from the source.

If the distances are wrong the route planner will make decisions based on incorrect fuel costs and may choose a suboptimal route instead of the true minimum cost path.
"""


# =============================================================================
# PART 4
# =============================================================================

def explain_search():
    """
    Returns
    -------
    str
        Your Part 4 README answers, written as a string.
        Must match what you wrote in README Part 4.

    TODO
    """
    return """
     **The failure mode:** A greedy algorithm will always choose the next unvisited relic as the next step 
but a locally cheap first step may force expensive later steps which increases the overall cost.
- **Counter-example setup:** Using the example from the assignment: S to B costs 1, S to C costs 2, S to D costs 2. From B, 
reaching C costs 100 but reaching D costs 1
- **What greedy picks:** Greedy picks B first since it is the cheapest at this point, but then must travel B to C at cost 100 to collect 
C making the total far higher.
- **What optimal picks:** The optimal route S to B to D to C to T costs only 4 by visiting relics in an order that avoids the expensive B to C edge.
- **Why greedy loses:** Greedy only looks one step ahead so it can't see that picking the nearest relic now may force a very expensive edge later in the route.
The algorithm must consider every possible order of visiting the relic chambers because the overall minimum fuel route depends on the entire sequence not just on choosing the locally cheapest next relic.

    """


# =============================================================================
# PARTS 5 + 6
# =============================================================================

def find_optimal_route(dist_table, spawn, relics, exit_node):
    """
    Parameters
    ----------
    dist_table : dict[node, dict[node, float]]
        Output of precompute_distances.
    spawn : node
    relics : list[node]
        Every node in this list must be visited at least once.
    exit_node : node
        The route must end here.

    Returns
    -------
    tuple[float, list[node]]
        (minimum_fuel_cost, ordered_relic_list)
        Returns (float('inf'), []) if no valid route exists.

    TODO
    """
    best = [float('inf'), []]

    relics_remaining = set(relics)
    relics_visited_order = []

    _explore(dist_table, spawn, relics_remaining, relics_visited_order,0, exit_node, best)

    return (best[0], best[1])


def _explore(dist_table, current_loc, relics_remaining, relics_visited_order,
             cost_so_far, exit_node, best):
    """
    Recursive helper for find_optimal_route.

    Parameters
    ----------
    dist_table : dict[node, dict[node, float]]
    current_loc : node
    relics_remaining : collection
        Your chosen data structure from README Part 5b.
    relics_visited_order : list[node]
    cost_so_far : float
    exit_node : node
    best : list
        Mutable container for the best solution found so far.

    Returns
    -------
    None
        Updates best in place.

    TODO
    Implement: base case, pruning, recursive case, backtracking.

    REQUIRED: Add a 1-2 sentence comment near your pruning condition
    explaining why it is safe (cannot skip the optimal solution).
    This comment is graded.
    """
    if not relics_remaining:
        final_leg = dist_table[current_loc].get(exit_node, float('inf'))
        total_cost = cost_so_far + final_leg
        if total_cost < best[0]:
            best[0] = total_cost
            best[1] = relics_visited_order.copy()
        return

    # Pruning
    min_to_next = min(
        dist_table[current_loc].get(r, float('inf'))
        for r in relics_remaining
    )
    min_to_exit = min(
        dist_table[r].get(exit_node, float('inf'))
        for r in relics_remaining
    )

    # If either is inf this branch can never reach a valid solution
    if min_to_next == float('inf') or min_to_exit == float('inf'):
        return

    lower_bound = cost_so_far + min_to_next + min_to_exit

    # Safe to prune here because the lower bound uses real shortest path distances
    # so it never overestimates. If this branch can't beat best[0] even in the best
    # case then it won't have the optimal solution so we can skip it.
    if lower_bound >= best[0]:
        return


    for r in list(relics_remaining):
        leg = dist_table[current_loc].get(r, float('inf'))
        if leg == float('inf'):
            continue  # unreachable relic

        relics_remaining.remove(r)
        relics_visited_order.append(r)

        _explore(dist_table, r, relics_remaining, relics_visited_order,
                 cost_so_far + leg, exit_node, best)

        # Backtracking
        relics_visited_order.pop()
        relics_remaining.add(r)


# =============================================================================
# PIPELINE
# =============================================================================

def solve(graph, spawn, relics, exit_node):
    """
    Parameters
    ----------
    graph : dict[node, list[tuple[node, int]]]
    spawn : node
    relics : list[node]
    exit_node : node

    Returns
    -------
    tuple[float, list[node]]
        (minimum_fuel_cost, ordered_relic_list)
        Returns (float('inf'), []) if no valid route exists.

    TODO
    """
    dist_table = precompute_distances(graph, spawn, relics, exit_node)

    return find_optimal_route(dist_table, spawn, relics, exit_node)


# =============================================================================
# PROVIDED TESTS (do not modify)
# Graders will run additional tests beyond these.
# =============================================================================

def _run_tests():
    print("Running provided tests...")

    # Test 1: Spec illustration. Optimal cost = 4.
    graph_1 = {
        'S': [('B', 1), ('C', 2), ('D', 2)],
        'B': [('D', 1), ('T', 1)],
        'C': [('B', 1), ('T', 1)],
        'D': [('B', 1), ('C', 1)],
        'T': []
    }
    cost, order = solve(graph_1, 'S', ['B', 'C', 'D'], 'T')
    assert cost == 4, f"Test 1 FAILED: expected 4, got {cost}"
    print(f"  Test 1 passed  cost={cost}  order={order}")

    # Test 2: Single relic. Optimal cost = 5.
    graph_2 = {
        'S': [('R', 3)],
        'R': [('T', 2)],
        'T': []
    }
    cost, order = solve(graph_2, 'S', ['R'], 'T')
    assert cost == 5, f"Test 2 FAILED: expected 5, got {cost}"
    print(f"  Test 2 passed  cost={cost}  order={order}")

    # Test 3: No valid path to exit. Must return (inf, []).
    graph_3 = {
        'S': [('R', 1)],
        'R': [],
        'T': []
    }
    cost, order = solve(graph_3, 'S', ['R'], 'T')
    assert cost == float('inf'), f"Test 3 FAILED: expected inf, got {cost}"
    print(f"  Test 3 passed  cost={cost}")

    # Test 4: Relics reachable only through intermediate rooms.
    # Optimal cost = 6.
    graph_4 = {
        'S': [('X', 1)],
        'X': [('R1', 2), ('R2', 5)],
        'R1': [('Y', 1)],
        'Y': [('R2', 1)],
        'R2': [('T', 1)],
        'T': []
    }
    cost, order = solve(graph_4, 'S', ['R1', 'R2'], 'T')
    assert cost == 6, f"Test 4 FAILED: expected 6, got {cost}"
    print(f"  Test 4 passed  cost={cost}  order={order}")

    # Test 5: Explanation functions must return non-placeholder strings.
    for fn in [explain_problem, dijkstra_invariant_check, explain_search]:
        result = fn()
        assert isinstance(result, str) and result != "TODO" and len(result) > 20, \
            f"Test 5 FAILED: {fn.__name__} returned placeholder or empty string"
    print("  Test 5 passed  explanation functions are non-empty")

    print("\nAll provided tests passed.")



if __name__ == "__main__":
    _run_tests()
