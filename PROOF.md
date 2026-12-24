# Proofs

Digraphs are finite; loops and parallel arcs are allowed; a loop at v counts once in the in-degree d-(v) and once in the out-degree d+(v). A vertex is *internal* if d-(v) > 0 and d+(v) > 0.

**Condition (O).** If a colour c occurs at v, then c occurs an odd number of times on each non-empty one of the two sets "arcs into v" and "arcs out of v". An *odd edge colouring* satisfies (O) for all v and c, and chi'_o(D) is the least number of colours.

So at an internal vertex a colour that occurs must occur an odd number of times among the in-arcs and an odd number of times among the out-arcs. In particular

    (*)  the in-arcs and the out-arcs of an internal vertex carry the same set of colours.

A digraph is *internally even* if d-(v) + d+(v) is even at every internal vertex. An internal vertex is *deficient* if d-(v) != d+(v) and min(d-(v), d+(v)) <= 2.

## 1. Conjecture 2: four colours do not suffice, and no constant does

**Theorem 1.** For every n >= 3 there is a strongly connected digraph D_n on n-1 vertices with d+(v) = d-(v) for all v and chi'_o(D_n) = n. There is also one without loops, parallel arcs and 2-cycles.

*Construction.* The vertices are x_2, ..., x_n. The arcs are k-1 parallel arcs x_{k-1} -> x_k for 3 <= k <= n, two arcs x_n -> x_2, and one arc x_n -> x_k for each 3 <= k <= n (a loop for k = n).
Then d-(x_k) = d+(x_k) = k for all k.

*At least n colours.* Claim: the k arcs into x_k have k different colours. For k = 2 the two arcs cannot have the same colour, because it would occur exactly twice. Let k >= 3 and let the claim hold for k-1.
By (*) the k-1 arcs out of x_{k-1} carry all k-1 colours seen on the arcs into x_{k-1}, so they have k-1 different colours. All of them go into x_k. One more arc goes into x_k; if it had one of these colours, that colour would occur exactly twice on the arcs into x_k.
So there are k different colours. Take k = n.

*n colours suffice.* Take n directed cycles: twice x_n -> x_2 -> x_3 -> ... -> x_n, and for each 3 <= j <= n the cycle x_n -> x_j -> x_{j+1} -> ... -> x_n (a loop for j = n). They use x_{k-1} -> x_k exactly 2 + (k-3) = k-1 times, so they partition the arcs.
Give each cycle its own colour. At each vertex a colour occurs either not at all or once in and once out.

*Without loops and parallel arcs.* Replace each arc u -> v by a path u -> p -> q -> v with new vertices p, q. The three arcs of the path must have the same colour, so the odd edge colourings correspond to each other. QED

**A small example.** Vertices r, s, t, y, z; arcs r -> y twice, s -> y once, y -> z three times, t -> z twice. The two arcs out of r have different colours a, b. The arc s -> y has a third colour c, since otherwise a or b would occur twice at y. By (*) the arcs y -> z have the colours a, b, c.
The two arcs out of t have different colours. Now no colour can occur three times on the arcs into z, so each occurs once: five colours. Five suffice: colour the arcs into z differently and match the arcs into y to the arcs out of y. So 8 arcs already need 5 colours.

## 2. Conjecture 1: no deficient vertex is not enough

**Theorem 2.** The digraph with vertices s, v, two arcs s -> v and three loops at v is internally even, has no deficient vertex, and has no odd edge colouring with any number of colours.

**Lemma.** Let X be a set of internal vertices. In an odd edge colouring each colour occurs an even number of times on the arcs between X and the rest.

*Proof.* For v in X the numbers of c-arcs out of v and into v are both odd or both 0, so their difference is even. The sum of the differences over X is (c-arcs leaving X) - (c-arcs entering X). QED

*Proof of Theorem 2.* d-(v) = 5 and d+(v) = 3, so the sum is even and the minimum is 3. By the lemma for X = {v}, every colour occurs 0 or 2 times on the two arcs s -> v, so they have the same colour. At s this colour occurs exactly twice, which (O) forbids. QED

In the same way no internally even digraph with exactly one source and no sink has an odd edge colouring. More examples:
- replacing each arc of the example by a path of three arcs removes loops and parallel arcs; the new vertices have d- = d+ = 1;
- without sources and sinks: vertices J, t, A, three loops at J, three loops at A, two arcs J -> t, two arcs t -> A. By the lemma for {J} the arcs J -> t have the same colour, but at t it would occur twice.

**What is true.** If d+(v) = d-(v) at every internal vertex, then D has an odd edge colouring. *Proof.* Remove directed cycles one after another, then maximal directed paths. Balance at internal vertices is kept, so each path starts at a source of D and ends at a sink of D.
The arcs are thus partitioned into simple directed cycles and simple paths from sources to sinks. Give each piece its own colour. QED

So every counterexample to Conjecture 1 has a vertex with d- != d+ and both at least 3.

## 3. Question 2: odd k-edge colouring is NP-complete for every fixed k >= 3

**Theorem 3.** For every fixed k >= 3 it is NP-complete to decide whether a digraph has an odd edge colouring with at most k colours, even for simple acyclic digraphs whose underlying graph is bipartite.

*Proof.* The problem is in NP. Let G be a simple graph. D_G has for each vertex v of G a vertex v', a source s_v with one arc s_v -> v' and, if the degree of v in G is even, a sink p_v with one arc v' -> p_v; for each edge uv of G it has a sink t_uv with arcs u' -> t_uv and v' -> t_uv. So d-(v') = 1 and d+(v') is odd.

If D_G has an odd edge colouring, then by (*) all arcs at v' have one colour f(v). The two arcs into t_uv have the colours f(u), f(v), and a common colour would occur exactly twice. So f is a proper colouring of the vertices of G.
Conversely let f be a proper colouring and colour all arcs at v' with f(v). This colour occurs once into v' and an odd number of times out of v'; at t_uv two different colours occur once each. So (O) holds.

Hence chi'_o(D_G) = chi(G) if G has an edge. Deciding whether chi(G) <= k is NP-complete for every fixed k >= 3 (Garey, Johnson, Stockmeyer 1976 for k = 3; add k-3 vertices joined to everything). QED

The vertices v' are deficient. They can be avoided: replace s_v -> v' by three arcs into v', one from s_v and two from a new vertex J_v with three loops, and add sinks p until d+(v') is odd and at least 3. By the lemma for {J_v} the two arcs from J_v have the same colour, so the third arc into v' has it as well, and all arcs at v' have one colour.
