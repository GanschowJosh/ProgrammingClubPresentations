# Section 1 — Algorithm Complexity

## Why Complexity Exists

* Computers are fast but problems grow faster
* Need to know which solutions scale well for giant problems
* Complexity is essentially a way to predict this

---

## Worst-Case Thinking

* Big-O = upper bound on runtime or space
* Removes randomness, machine speed, implementation tricks
* As n -> ∞, we need something asymptotic

e.g. n = $10^9$

* O(n) -> ~1 second
* O(n²) -> about 31 years

---

## Ranking Common Complexities

From best -> worst

1. O(1) constant
2. O(log n) search structures
3. O(n) scan
4. O(n log n) sorting
5. O(n²) dense graph DP
6. O(2ⁿ) brute force
7. O(n!) whatever

We want shortest path algorithms close to O(n + m).

---

## Graph Basics for SSSP

* V = number of vertices
* E = number of edges
* Weighted vs. unweighted
* Directed vs. undirected

Memory:

* Adjacency list: O(V + E)

SSSP: shortest path from one source to all nodes.

---

##  Runtime Goals for SSSP

| Performance Target | When Possible?   |
| -----------------: | ---------------- |
|           O(V + E) | Unweighted only  |
|         O(E log V) | Current standard |
|              O(VE) | If you're nasty  |

Weighted case still has overhead

---

# Section 2 — BFS

## BFS Intuition

* Explore in layers from the source
* Each layer = +1 edge
* Unit weights (basically unweighted) -> shortest paths

---

## BFS Pseudocode (High-Level)

```
queue <- [source]
dist[source] <- 0
while queue not empty:
    u <- pop_front(queue)
    for each (u -> v):
        if dist[v] not set:
            dist[v] <- dist[u] + 1
            push_back(queue, v)
```

---

## BFS Limitations

For weighted graphs:

* Few edges != cheap path
* BFS can choose more expensive paths

Need something that considers weights; enter Dijkstra.

---

# Section 2.5 — Space Complexity Primer

## Time vs Space

* Time = speed
* Space = memory
* Trade-offs exist

If structure spills to disk -> performance tanks.

---

## Graph Space Costs

| Representation   | Space    | Notes                |
| ---------------- | -------- | -------------------- |
| Adjacency list   | O(V + E) | Sparse default       |
| Adjacency matrix | O(V²)    | Only for tiny graphs |

---

## SSSP Space Breakdown

| Component      | Dijkstra |  BFS |
| -------------- | :------: | :--: |
| Distance array |   O(V)   | O(V) |
| Visited flags  |   O(V)   | O(V) |
| PQ / Queue     |   O(V)   | O(V) |

All optimal SSSP uses Θ(V) space.

Priority queue choice affects constants and cache behavior.

--- 
<div style="page-break-after: always;"></div>

## Radix Heap Space

* Bucket grouping by bit differences
* Still O(V)
* Better locality than pointer-heavy heaps

---

# Section 3 — Dijkstra’s Algorithm

## Main Idea

Always expand the lowest-cost node on the frontier of our current space.

Uses a min-priority queue to track candidates.

---

## Dijkstra Visualization

Spread outward by distance, not hops.

Once popped from PQ -> distance is final.

---

## Dijkstra Pseudocode

```
dist[] <- INF
dist[s] <- 0
PQ <- { (0, s) }

while PQ not empty:
    (du, u) <- pop_min(PQ)
    if du > dist[u]: continue
    for each edge (u -> v, w):
        if dist[u] + w < dist[v]:
            dist[v] <- dist[u] + w
            push(PQ, (dist[v], v))
```

---

## Priority Queue Complexity

Each check against current distance (called relaxation) -> push into PQ (log V)

Total -> **O(E log V)**

The log factor is the bottleneck.

---

# Section 4 — Current Landscape of SSSP

## Weight Categories

| Weights       | Algorithm    | Performance  |
| ------------- | ------------ | ------------ |
| All = 1       | BFS          | Optimal      |
| Positive      | Dijkstra     | log overhead |
| Some negative | Bellman-Ford | O(VE)        |
| Arbitrary     | Johnson      | Mixed        |

---

## Real-World Weight Constraints

Positive integer weights with small bound C (maximum edge weight) are common:

* Road networks
* Telecom / latency tiers
* Grids with move costs

Small C can really help

---

## What We Want

* Positive bounded weights
* Near-linear runtime
* Hardware-friendly

Dijkstra results but faster basically

---

# Section 5 — The New Algorithm

Monotone Integer SSSP — **O(E + V log log C)**
(Haeupler et al., 2022–2024)

## The Trick

Replace the heap with bucket-based PQ.

Distances are integers -> bucket by value ranges.

---

## Hierarchical Bucketing

```
[0-15] [16-31] [32-47] ...
```

Quickly find next non-empty bucket.

Operations -> log log C.

---

## Why This Works

* Weights in [1, C]
* Distances increase monotonically (never decreases)
* Jumps between buckets are small

Most work is cheap.

---

## Radix Heap (Core)

* Monotone keys only
* Bucket based on highest differing bit from current min
* ~ log log C buckets

---

## Radix Heap Example

Current min = 20 (10100)

Distances:

* 21 (10101)
* 22 (10110)
* 30 (11110)

Group by differing bit

---

## Radix Bucket Indexing

```
bucket i holds keys with highest differing bit = i
```

After extract-min:

* Rebuild bucket for previous-min range

Better cache locality (don't need to hit RAM)

---

## Operations

| Operation    |            Cost |
| ------------ | --------------: |
| insert       |  O(1) amortized |
| decrease-key |  O(1) amortized |
| extract-min  | O(log C) per op |

Total -> **O(E + V log C)** -> improved to **log log C** with hierarchy.

---

## PQ Comparison

| Feature            | Binary Heap | Radix Heap |
| ------------------ | ----------- | ---------- |
| Structure          | Tree        | Buckets    |
| Pointer chasing    | High        | Low        |
| Cache friendliness | Medium      | High       |
| Theoretical speed  | Worse       | Better     |

Bottleneck reduced: log V -> log log C

---

## Complexity Table

| Algorithm       | Full Complexity               |
| --------------- | ----------------------------- |
| Binary Dijkstra | O(E log V)                    |
| Fibonacci Heap  | O(E log V) amortized, complex |
| New Algorithm   | O(E + V log log C)            |

If C is small -> ~ O(E + V)

---

## Pseudocode

```
Initialize distances and radix heap H
push(source)
while H not empty:
    u <- extract_min(H)
    for (u -> v, w):
        if dist[u] + w < dist[v]:
            dist[v] <- dist[u] + w
            H.insert(v)
```

Same logic as Dijkstra — better PQ operation speed

---

## Practical Wins

Graph sizes: 10⁸–10¹⁰ edges

Applications:

* Mapping and routing
* Telecom
* Robotics

Now it's way faster for big stuff

---

## Limitations

* Positive integer weights only
* No negative edges
* Large C -> log log C grows (slowly)

Overall, worth it

---

# Section 6 — Wrap-Up

## Summary

* BFS -> optimal for unweighted
* Dijkstra -> general positive weights
* New algorithm -> near-linear for bounded weights

---

## Why It Matters

* Faster navigation
* Planet-scale routing
* Better real-time behavior

Better algorithms -> faster and better systems. Google maps will find your route in like 0.5s instead of 1.5s.

---

## Final Thought

Fundamentally the same algorithm as dijkstra, just with a bottleneck improved.

Questions?
