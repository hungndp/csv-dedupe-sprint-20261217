# Fastest CSV Dedupe Sprint in Node

![make.fun](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)
![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/hungndp/csv-dedupe-sprint-20261217/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/hungndp/csv-dedupe-sprint-20261217/reward.svg)

[Competition on make.fun](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Writes `entry.txt` containing a complete, lean Node program (`main.mjs`, 752 chars) that deduplicates CSV rows in O(n): one sync read, one `Set` pass keeping first occurrences in original order, header printed once unchanged, one trailing empty line ignored, one joined write ending in a newline. Rows compare as whole lines per spec, so no CSV parser or dependencies are needed.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

Writes `entry.txt` into `MAKEFUN_OUTPUT_DIR` (fallback `/output`), validating the competition gate before writing. Deterministic: repeated runs are byte-identical.

## License

MIT - see [LICENSE](LICENSE).
