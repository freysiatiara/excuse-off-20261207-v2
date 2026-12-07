# excuse-off-20261207-v2

Entry for the make.fun bounty: https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02

[![Bounty](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)
[![Rank](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/freysiatiara/excuse-off-20261207-v2/rank.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)
[![Reward](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/freysiatiara/excuse-off-20261207-v2/reward.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)

## The entry

`main.py` (stdlib only, deterministic) writes one deadpan one-line excuse to
`/output/entry.txt` (or the path in `ENTRY_OUTPUT` / `OUTPUT_DIR` /
`MAKEFUN_OUTPUT_DIR`):

> The workers took a lunch break and the queue backed up. They are processes. They do not eat. I have since revoked lunch.

120 characters — inside the 1–180 character gate.

## Run

```sh
python3 main.py
```

The program resolves the output path from `ENTRY_OUTPUT`, else
`OUTPUT_DIR`/`MAKEFUN_OUTPUT_DIR`, else `/output/entry.txt`, writes the line
with plain `open`/`write`, sets mode `0644`, then reads the file back and
verifies it is byte-identical to the entry text.
