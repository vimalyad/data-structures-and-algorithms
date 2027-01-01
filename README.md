# Data Structures and Algorithms

[Problem index](docs/problem-index.md) · [Practice by month](leetcode/) · [Complexity notes](docs/complexity-analysis.md)

Explore Java implementations by topic or follow the practice archive from March 2025 through April 2026. The archive keeps multiple approaches to the same problem together, including solutions written in Ruby and TypeScript.

## Where to start

| Question | Examples |
| --- | --- |
| How does a search narrow its candidates? | [Binary search trees](data-structures/binary-trees/binary_search_tree/) · [Tries](data-structures/tries/) |
| How can we avoid repeated work? | [Recursion](algorithms/recursion/) · [Dynamic programming](algorithms/dynamic-programming/) · [Backtracking](algorithms/backtracking/) |
| How do we manage a stream of values? | [Stacks](data-structures/stacks/) · [Queues](data-structures/queues/) · [Heaps](data-structures/heaps/) |
| How do we represent relationships? | [Linked lists](data-structures/linked-lists/) · [Graphs](data-structures/graphs/) · [Hash maps](data-structures/hash-maps/) |
| How do we process ranges? | [Arrays](data-structures/arrays/) · [Segment trees](data-structures/segment-trees/) |
| How do we reason about numbers? | [Number theory](algorithms/number-theory/) · [Bit manipulation](algorithms/bit-manipulation/) |

## From a trie to autocomplete

Start with the [trie examples](data-structures/tries/). A prefix lookup finds a subtree, but a search box also needs an ordered list of suggestions. Compare traversing that subtree on every keystroke with the precomputed top ten results in [Typeahead](https://github.com/vimalyad/typeahead). What changes when the ranking depends on recent searches?

## Collection statistics

<!-- stats -->
| Collection | Java | Ruby | TypeScript |
| --- | ---: | ---: | ---: |
| Topic examples | 217 | 0 | 0 |
| Practice archive | 364 | 6 | 3 |
| **Total** | **581** | **6** | **3** |

The archive spans **14 months** and also contains 47 Markdown files and 2 text files. Counts refer to files, including helpers and alternate solutions. They do not measure unique problems or consecutive days.
<!-- /stats -->

## Run the Java examples

Use JDK 25 or newer. Some examples use compact source files. From the repository root, compile the topic collection together so shared classes are available.

```sh
mkdir -p out
find algorithms data-structures -name '*.java' > out/sources.txt
javac --release 25 -proc:none -d out @out/sources.txt
java -cp out recursion.factorial
```

The example prints 24 and 10 for the factorial and sum of the integers from 1 through 4.

Practice files reuse class names. Compile them separately with `java scripts/CheckArchive.java`. The checker includes a sibling TreeNode helper where available and removes temporary class files on exit. Compilation checks syntax and dependencies. It does not verify the answers against an online judge.

## Maintain the index

1. Add a topic example or a practice file under `leetcode/YYYY/MM-month/`. Keep alternatives in separate files.
2. For an archive entry, add a tab-separated row to [archive.tsv](scripts/archive.tsv) with the path relative to leetcode, topic and descriptive title.
3. Run `python3 scripts/build_index.py` and commit the generated statistics and indexes. Use `python3 scripts/build_index.py --check` to check freshness without writing.

Maintained by [Vimal Kumar Yadav](https://github.com/vimalyad).
