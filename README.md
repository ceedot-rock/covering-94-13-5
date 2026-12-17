# A 108,116-block covering for C(94, 13, 5)

**Corey R. Ptaszenski ? Slid Phi Labs, inc**

[Read the preprint](geometry/Ptaszenski-108116.pdf) ? [Download the supplementary files](https://github.com/ceedot-rock/covering-94-13-5/releases/download/v3.0.0/Ptaszenski-108116-supplement.zip) ? [Review the construction](geometry/README.md)

This preprint is open for independent review. It gives a covering with 17,120 fewer blocks than the earlier product construction below. All 54,891,018 five-sets are covered. The result is an upper bound. Optimality and global priority remain unconfirmed.

With Python and NumPy installed, run `python geometry/verify_witness.py` from the repository root to verify the explicit blocks. To reconstruct the design from the saved trials and check the reductions, run `python geometry/reduce_pairs.py`. In the standalone supplement, omit the `geometry/` prefix.

Please report independent checks, corrections, and prior constructions in [Issues](https://github.com/ceedot-rock/covering-94-13-5/issues).

---

# Product constructions for covering designs

[Read the preprint](Covering-bounds.pdf) by Corey R. Ptaszenski, Slid Phi Labs, inc. [Public release of the 94-point result](https://github.com/ceedot-rock/covering-94-13-5/releases/tag/v1.0.0).

All twelve additional product constructions are stored in witnesses/. Run python certify.py with NumPy and assertions enabled to check every component, reconstruct each design, and compare it against the stored bytes. Run python crosscheck.py for a second direct enumeration on five smaller cases. Run python verify.py for the original 94-point design. The PDF can be regenerated with python paper.py and ReportLab. Each binary stores one sorted block per k unsigned bytes, with labels 1 through v. The manifest records hashes, counts and credits. The 101 components are reordered binary extracts from Daniel Gordon's [LJCR v1.2](https://doi.org/10.5281/zenodo.19735294) and [v1.2.1](https://doi.org/10.5281/zenodo.24119701), under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The two releases list matching checksums for covers.json and coverdata.json. The component labels were sorted and the outputs combine and relabel the source designs.

The preprint compares these with [Numaro's July results](https://numaro.tech/research/covering-designs-la-jolla-2026/). No claim of global priority is made. The live tables could not be fully checked.

## Results

The 13 constructions improve on the cited La Jolla table. Four also improve on the published Numaro counts. The largest reduction against La Jolla is 20,044 blocks for C(77,25,8). This is a preprint and has not been peer reviewed.

| (v, k, t) | La Jolla | Constructed | Saved |
|---|---:|---:|---:|
| [(61, 12, 6)](witnesses/61-12-6.bin) | 187,936 | 187,470 | 466 |
| [(65, 17, 7)](witnesses/65-17-7.bin) | 183,815 | 182,341 | 1,474 |
| [(66, 13, 6)](witnesses/66-13-6.bin) | 186,439 | 184,996 | 1,443 |
| [(68, 18, 7)](witnesses/68-18-7.bin) | 174,239 | 173,096 | 1,143 |
| [(75, 10, 5)](witnesses/75-10-5.bin) | 166,799 | 166,692 | 107 |
| [(77, 25, 8)](witnesses/77-25-8.bin) | 179,223 | 159,179 | 20,044 |
| [(79, 21, 7)](witnesses/79-21-7.bin) | 165,213 | 147,708 | 17,505 |
| [(80, 16, 6)](witnesses/80-16-6.bin) | 155,960 | 150,732 | 5,228 |
| [(81, 11, 5)](witnesses/81-11-5.bin) | 148,763 | 147,570 | 1,193 |
| [(81, 23, 7)](witnesses/81-23-7.bin) | 88,505 | 88,484 | 21 |
| [(86, 23, 7)](witnesses/86-23-7.bin) | 153,683 | 139,766 | 13,917 |
| [(92, 7, 4)](witnesses/92-7-4.bin) | 132,580 | 131,102 | 1,478 |
| [(94, 13, 5)](94-13-5.bin) | 129,337 | 125,236 | 4,101 |

## A 125,236-block covering for C(94, 13, 5)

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

## Update Dec 17, 2026: 108,103 blocks

Certificate: `witnesses/94-13-5-108103.txt` — 108,103 blocks, labels 1..94,
sha256 de8c501d0f38205158211369c1a3b2f048c21e07cbfe747626dc074a6990129a.
Verified: 54,891,018 of 54,891,018 five-sets covered, 0 missing, 0 duplicates.
16.42% under the frozen La Jolla listed bound of 129,337. Live
coveringrepository.com bound unverified at posting; no live-record claim.
