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

## Entry 3 – [Date]: [Short description]

_Your entry here._

---

## Entry 4 – [Date]: Post-Implementation Reflection

> Required. Written after your implementation is complete. Describe what you would
> change or improve given more time.

_Your entry here._

---

## Final Entry – [Date]: Time Estimate

> Required. Estimate minutes spent per part. Honesty is expected; accuracy is not graded.

| Part | Estimated Hours |
|---|-----------------|
| Part 1: Problem Analysis | 1hr             |
| Part 2: Precomputation Design |                 |
| Part 3: Algorithm Correctness |                 |
| Part 4: Search Design |                 |
| Part 5: State and Search Space |                 |
| Part 6: Pruning |                 |
| Part 7: Implementation |                 |
| README and DEVLOG writing |                 |
| **Total** |                 |
