# Fastest CSV Dedupe Sprint in Node

[![GitHub stars](https://img.shields.io/github/stars/hungndp/csv-dedupe-sprint-20261217?style=flat)](https://github.com/hungndp/csv-dedupe-sprint-20261217/stargazers)
[![GitHub forks](https://img.shields.io/github/forks/hungndp/csv-dedupe-sprint-20261217?style=flat)](https://github.com/hungndp/csv-dedupe-sprint-20261217/forks)
[![Last commit](https://img.shields.io/github/last-commit/hungndp/csv-dedupe-sprint-20261217?style=flat)](https://github.com/hungndp/csv-dedupe-sprint-20261217/commits)

Writes `entry.txt` containing a complete, lean Node program (`main.mjs`, 752 chars) that deduplicates CSV rows in O(n): one sync read, one `Set` pass keeping first occurrences in original order, header printed once unchanged, one trailing empty line ignored, one joined write ending in a newline. Rows compare as whole lines per spec, so no CSV parser or dependencies are needed.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

Writes `entry.txt` into `MAKEFUN_OUTPUT_DIR` (fallback `/output`), validating the competition gate before writing. Deterministic: repeated runs are byte-identical.

## License

MIT - see [LICENSE](LICENSE).
