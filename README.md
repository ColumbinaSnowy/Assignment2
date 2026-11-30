# Codility Problem Set – Five Solutions

| # | Problem | Lesson | Technique | Time |
|---|---------|--------|-----------|------|
| 1 | [NailingPlanks](https://app.codility.com/programmers/lessons/14-binary_search_algorithm/nailing_planks/) | 14 | Binary search + prefix sums | O((N+M) log M) |
| 2 | [MinMaxDivision](https://app.codility.com/programmers/lessons/14-binary_search_algorithm/min_max_division/) | 14 | Binary search on answer + greedy | O(N log ΣA) |
| 3 | [CountDistinctSlices](https://app.codility.com/programmers/lessons/15-caterpillar_method/count_distinct_slices/) | 15 | Caterpillar (two pointers) | O(N) |
| 4 | [NumberOfDiscIntersections](https://app.codility.com/programmers/lessons/6-sorting/number_of_disc_intersections/) | 6 | Sorting + sweep | O(N log N) |
| 5 | [CountTriangles](https://app.codility.com/programmers/lessons/15-caterpillar_method/count_triangles/) | 15 | Sorting + caterpillar | O(N²) |

## Files
- `nailing_planks.py`, `min_max_division.py`, `count_distinct_slices.py`,
  `number_of_disc_intersections.py`, `count_triangles.py` – solutions
- `test_all.py` – checks every solution against a brute-force version on random inputs
- `pseudocode/` – photos of handwritten pseudocode
- `Codility_Report.pdf` – submitted report

## Run
```
python3 count_triangles.py   # runs the Codility example
python3 test_all.py          # random tests
```

## Citations
- Problem statements: Codility Lessons 6, 14 and 15 (links above).
- AI assistance: Claude (Anthropic), used to help write and test the solutions. Conversation: https://claude.ai/share/8525361d-1ec3-4d35-a668-32b7deea7477
