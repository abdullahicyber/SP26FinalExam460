# The Torchbearer

**Student Name:** Abdullahi Abdirahman
**Student ID:** 132839561
**Course:** CS 460 – Algorithms | Spring 2026

> This README is your project documentation. Write it the way a developer would document
> their design decisions , bullet points, brief justifications, and concrete examples where
> required. You are not writing an essay. You are explaining what you built and why you built
> it that way. Delete all blockquotes like this one before submitting.

---

## Part 1: Problem Analysis

> Document why this problem is not just a shortest-path problem. Three bullet points, one
> per question. Each bullet should be 1-2 sentences max.

- **Why a single shortest-path run from S is not enough:**
A single shortest-path run from S only gives the cheapest cost from the entrance to each reachable node. 
It does not decide which relic chamber should be visited first or last.

- **What decision remains after all inter-location costs are known:**
You still need to decide the order in which to visit the relic chambers. 
Different sequences produce different total costs.

- **Why this requires a search over orders (one sentence):**
This requires a search over orders because different relic visit sequences can collect the same relics 
but produce different total fuel costs.

---

## Part 2: Precomputation Design

### Part 2a: Source Selection

> List the source node types as a bullet list. For each, one-line reason.

| Source Node Type | Why it is a source |
|------------------|---|
| Start Node       |We need cheapest distances from S to each relic |
| Each relic node     |We need cheapest distances from each relic to every other relic |

### Part 2b: Distance Storage

> Fill in the table. No prose required.

| Property | Your answer                                                                           |
|---|---------------------------------------------------------------------------------------|
| Data structure name | A 2d dictionary                                                                       |
| What the keys represent | The keys represent the source nodes and the destination nodes                         |
| What the values represent | A dictionary mapping every destination node to its minimum fuel cost from that source |
| Lookup time complexity | O_1                                                                                   |
| Why O(1) lookup is possible | Both dictionary layers use Python hash tables giving constant-time lookup             |

### Part 2c: Precomputation Complexity

> State the total complexity and show the arithmetic. Two to three lines max.

- **Number of Dijkstra runs:** k + 1 (one from S and one from each of the k relics)
- **Cost per run:** O(m log n)
- **Total complexity:** O((k + 1) · m log n)
- **Justification (one line):** : We call Dijkstra once for every source node and since each call scans all m edges we mulitpy the cost per run by the runs

---

## Part 3: Algorithm Correctness

### Part 3a: What the Invariant Means

> Two bullets: one for finalized nodes, one for non-finalized nodes.
> Do not copy the invariant text from the spec.

- **For nodes already finalized (in S):**
Once a vertex is removed from the priority queue and placed in visited its current cost equals the true minimum distance and that value is permanent

- **For nodes not yet finalized (not in S):**
The cost stored for any remaining vertex is only the best estimate found via paths whose intermediate nodes were finalized and that means it could change

### Part 3b: Why Each Phase Holds

> One to two bullets per phase. Maintenance must mention nonnegative edge weights.

- **Initialization : why the invariant holds before iteration 1:**
At the start dist[source] is set to 0 and every other dist value is inf and S is empty so the invariant is true for all vertices.

- **Maintenance : why finalizing the min-dist node is always correct:**
Because edge weights are nonnegative and no future path through unvisited nodes can produce a shorter route to it so it is safe to finalize.

- **Termination : what the invariant guarantees when the algorithm ends:**
When the queue is empty every reachable node has been finalized, so every dist[v] holds the true shortest path cost from the source.

### Part 3c: Why This Matters for the Route Planner

> One sentence connecting correct distances to correct routing decisions.

If the distances are wrong the route planner will make decisions based on incorrect fuel costs and may choose a suboptimal route instead of the true minimum cost path.

---

## Part 4: Search Design

### Why Greedy Fails

> State the failure mode. Then give a concrete counter-example using specific node names
> or costs (you may use the illustration example from the spec). Three to five bullets.

- **The failure mode:** A greedy algorithm will always choose the next unvisited relic as the next step 
but a locally cheap first step may force expensive later steps which increases the overall cost.
- **Counter-example setup:** Using the example from the assignment: S to B costs 1, S to C costs 2, S to D costs 2. From B, 
reaching C costs 100 but reaching D costs 1
- **What greedy picks:** Greedy picks B first since it is the cheapest at this point, but then must travel B to C at cost 100 to collect 
C making the total far higher.
- **What optimal picks:** The optimal route S to B to D to C to T costs only 4 by visiting relics in an order that avoids the expensive B to C edge.
- **Why greedy loses:** Greedy only looks one step ahead so it can't see that picking the nearest relic now may force a very expensive edge later in the route.

### What the Algorithm Must Explore

> One bullet. Must use the word "order."

- The algorithm must consider every possible order of visiting the relic chambers because the overall minimum fuel route depends on the entire sequence not just on choosing the locally cheapest next relic.

---

## Part 5: State and Search Space

### Part 5a: State Representation

> Document the three components of your search state as a table.
> Variable names here must match exactly what you use in torchbearer.py.

| Component | Variable name in code | Data type | Description |
|---|---|-----------|---|
| Current location |current_loc | node      |The chamber the Torchbearer is currently at |
| Relics already collected |relics_visited_order | list      |Ordered list of relics collected so far |
| Fuel cost so far |cost_so_far | float     |Total fuel spent to reach the current state |

### Part 5b: Data Structure for Visited Relics

> Fill in the table.

| Property | Your answer           |
|---|-----------------------|
| Data structure chosen | Set                   |
| Operation: check if relic already collected | Time complexity: O(1) |
| Operation: mark a relic as collected | Time complexity:   O(1)   |
| Operation: unmark a relic (backtrack) | Time complexity:  O(1)    |
| Why this structure fits | A set makes it easy to track which relics are left and adding or removing during backtracking is fast                      |

### Part 5c: Worst-Case Search Space

> Two bullets.

- **Worst-case number of orders considered:** k!
- **Why:** In the worst case there is no pruning and it tries every possible ordering

---

## Part 6: Pruning

### Part 6a: Best-So-Far Tracking

> Three bullets.

- **What is tracked:** best[0] stores the lowest total fuel cost found so far, and best[1] stores the relic order that produced it.
- **When it is used:** at every recursive call since the lower bound is compared against best[0] before going further.
- **What it allows the algorithm to skip:** any partial route whose optimistic lower-bound is already ≥ best[0], because even in the best case it cannot beat the current optimum.

### Part 6b: Lower Bound Estimation

> Three bullets.

- **What information is available at the current state:** we know cost_so_far, which relics are still in relics_remaining and the shortest-path distances in dist_table
- **What the lower bound accounts for:** the fuel already spent, the cheapest possible leg from the current location to any remaining relic and the cheapest possible leg from any remaining relic to the exit.
- **Why it never overestimates:** _Your answer here._

### Part 6c: Pruning Correctness

> One to two bullets. Explain why pruning is safe.

- Pruning is safe because the lower bound never overestimates so any branch it cuts cannot contain the optimal solution.

---

## References

- https://www.geeksforgeeks.org/dsa/branch-and-bound-algorithm/
- Lecture slides
