# Development Log – The Torchbearer

**Student Name:** Abdullahi Abdirahman
**Student ID:** 132839561


---

## Entry 1 – May 7th: Initial Plan

I'm going to start with the run_dijkstra function and the readme tables. 
That's because everything else in the project depends on getting shortest-path distances first. 
Once thats done I'll connect the distance table to the route search. 
My next step will be to get a version of the explore function running. 
After that I can think about pruning. That's the part I'm most worried about. 
To test things I'll start with graphs. 
I know the answers for these so I can check my results. 
Then I'll move on to the provided tests in the file.

---

## Entry 2 – May 12: Exit node as a source

> Required. At least one entry must describe a bug, wrong assumption, or design change
> you encountered. Describe what went wrong and how you resolved it.

I finished part 2 and 3. Also I included exit_node as a source in select_sources because I thought 
I needed distances from every important node and because it was a parameter in the function. 
I fixed the issue by removing it from select_sources and only using the spawn node and 
relic nodes as sources. 

---

 Entry 3 – May 14: Final Day
---
Today I finished writing the search part of the project. 
I got find_optimal_route, _explore, and solve all working. 
The pruning was the hardest bit. 
At first I was just checking if cost_so_far was already worse than best[0] 
but that wasn't cutting enough branches. 
I changed it to use min_to_next and min_to_exit to get a better lower bound. 
I also added a check for infinity so the function stops early if a branch can never reach a valid solution.

## Entry 4 – [Date]: Post-Implementation Reflection

> Required. Written after your implementation is complete. Describe what you would
> change or improve given more time.

If I had more time I would want to measure how much fuel the pruning actually saves compared to a greedy approach. 
Right now I know the optimal solution beats greedy in cases like the spec example, 
but I never tested how big that difference gets on larger graphs with more relics.

---

## Final Entry – 5/14: Time Estimate

> Required. Estimate minutes spent per part. Honesty is expected; accuracy is not graded.

| Part | Estimated Hours |
|---|-----------------|
| Part 1: Problem Analysis | .5hr            |
| Part 2: Precomputation Design | 1hr             |
| Part 3: Algorithm Correctness | .5hr            |
| Part 4: Search Design | .5hr            |
| Part 5: State and Search Space | .5hr            |
| Part 6: Pruning | 1.5hr           |
| Part 7: Implementation | .5hr            |
| README and DEVLOG writing | 2hr             |
| **Total** | 7hr             |
