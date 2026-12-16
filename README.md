# A 125,236-block covering for C(94, 13, 5)

**Corey R. Ptaszenski**  
Slid Phi Labs, inc

An explicit construction establishes **C(94, 13, 5) ? 125,236**. It uses 4,101 fewer blocks (3.17%) than the 129,337 listed in Daniel Gordon?s [La Jolla Coverings Repository, version 1.2](https://doi.org/10.5281/zenodo.19735294). This comparison is specific to that release. Optimality and priority remain open here.

## Construction and proof

The covering number C(v, k, t) is the minimum number of k-element subsets of a v-element set needed to contain every t-element subset at least once.

Partition the 94 points into two sets of 47. On each half use the following families, indexed by the number of points that must be covered.

| Required points | Block width | Family size | Source |
|---:|---:|---:|---|
| 0 | 0 | 1 | The empty set |
| 1 | 2 | 24 | Pairs (1,2), (3,4), ?, (45,46), (1,47) |
| 2 | 5 | 113 | Michael Dambmann |
| 3 | 8 | 345 | Jan de Heer and Steve Muir |
| 4 | 11 | 866 | Jan de Heer and Steve Muir |
| 5 | 13 | 2,849 | Jan de Heer and Steve Muir |

For each i from 0 through 5, take every union of a block from family i on the left and a block from family 5?i on the right. Shift right-hand labels by 47. The two widths always sum to 13.

Any five-set has some i points on the left and 5?i on the right. Each part lies in a member of its corresponding family. Their union is one of the constructed blocks and contains the entire five-set. The six classes have distinct left widths, so their blocks are disjoint as families. The total is

**2 ? (2,849 + 24 ? 866 + 113 ? 345) = 125,236.**

## Reproduce the exhaustive check

Download the repository and run the following commands in its root with Python 3.10 or newer.

```sh
python -m pip install numpy
python verify.py
```

The verifier checks the distributed file against its digest, reconstructs it from the four base designs and compares the bytes. It separately enumerates all five-subsets of each block and marks their combinatorial ranks. For sorted zero-based indices x? through x?, the rank is the sum of binomial(x?, j) for j from 1 to 5. This indexes every five-set exactly once in the coverage array.

| Verified quantity | Result |
|---|---:|
| Distinct blocks | 125,236 |
| Required five-sets | 54,891,018 |
| Covered five-sets | 54,891,018 |
| Missing | 0 |

[94-13-5.bin](94-13-5.bin) contains lexicographically sorted blocks of 13 unsigned bytes each, with labels 1 through 94 and no header. Its SHA-256 digest is `2dda8c9b525166225c3380e837c88d2f6464565d8d66f52b681909dafcfb430a`.

## Sources and attribution

The four base JSON files are reformatted extracts of Daniel Gordon?s [La Jolla Coverings Repository](https://doi.org/10.5281/zenodo.19735294), covers.json, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The table credits the contributors of each design. The binary file combines and relabels those designs using a standard product construction. The contribution here is the parameter choice, explicit construction, and computational verification. OpenAI Codex assisted with the search, implementation, verification, and writing.
