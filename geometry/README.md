# C(94,13,5) at most 108,116

The file best.bin contains 108,116 distinct 13-point blocks. The previous product construction used 125,236. This saves 17,120 blocks (13.67%). All 54,891,018 five-sets are covered. The SHA-256 of best.bin is f9255be9b113dab26cbbd9d7d5e383da498820abf1694e9c0a8f673215d34f51.

## Proof and search

Represent points of PG(5,5) by nonzero vectors of length six over the field of five elements, normalized to first nonzero entry one. Each nonzero normal defines a hyperplane by a zero dot product. Every five selected vectors satisfy a nonzero common normal because their rank is at most five. Thus it suffices to cover the five-sets inside every hyperplane section. Skip sections smaller than five, pad sections up to width 13, and map local covering designs to the larger sections. The binary component files named by section size are sorted extracts from Daniel Gordon's [LJCR v1.2](https://doi.org/10.5281/zenodo.19735294), CC BY 4.0, with individual credits in credits.json. This is the induced covering method. The parameter search and reductions here make no claim of global priority.

The first PG(5,5) run produced 109,100 blocks and pruning retained 108,883. The PG(5,7) trial scored 116,964 before pruning. In the next 64 PG(5,5) simulations (12,000 proposal steps per seed) the final section costs after steepest descent averaged 108,900.125 and summed to 6,969,608. Seed 18 reached 108,434. The cheapest of the 358,328 one-point exchanges would add one to that section cost. This statement applies before block-level reductions.

The winning construction lost 172 redundant blocks and 146 more through pair replacements. The last full pass found zero deletions and zero two-to-one reductions. For a deletion to be possible no five-set can occur only in the deleted block. For a pair replacement the new block must contain all points of the private five-sets of either block and all five-sets covered by exactly that pair. These conditions are sufficient if their union fits in 13 points. A block with all 13 points forced cannot participate because its replacement must equal itself and the other block has a private five-set. A final direct colex rank enumeration independently verifies coverage. This proves a local stopping condition only. The recursive counting lower bound is 42,705.

## Reproduce

Use Python 3.12, NumPy and threadpoolctl. From this directory run python reduce_pairs.py to rebuild from the saved trials, check the reductions and compare the verified bytes with best.bin. Run python simulate.py in a separate copy to rerun the stochastic searches. To reproduce the initial trials run python optimize.py 94, python check.py, python audit.py and python optimize7.py 94. Binary witnesses store 13 sorted one-byte point labels per block, from 1 through 94, without a header.
