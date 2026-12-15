# Test results

Build loop: tournament in `CANDIDATES.md` (four angles scored against
the judge order), then draft, test, revise, test again.

## v1

First draft of the three-card formula, written into `main.py` and run:

```sh
python3 main.py /tmp/lock4-entry-v1.txt
wc -c /tmp/lock4-entry-v1.txt   # 1242
```

1242 characters. Over the 1000-character limit: fail.

Self-score against the judge order: consistency strong (verbatim card
plus hero reference), sound/lip-sync strong (voice before video, mouth
visible), visual quality thin (no aspect ratio, no negative lock
against text/watermark/extra people), reusability and clarity good.

## Revision

Cut 253 characters without dropping a rule: shorter headings, merged
lines, tighter phrasing in the sound card. Spent part of the savings
on the visual gaps: "no new clothes or hairstyle" in Card 1, "9:16.
No text, watermark or extra people" in Card 2. Kept the reject rule
and the regenerate-from-hero instruction from the tournament.

## v2 (final)

```sh
python3 main.py /tmp/lock4-run1.txt
python3 main.py /tmp/lock4-run2.txt
diff /tmp/lock4-run1.txt /tmp/lock4-run2.txt   # no differences
python3 main.py                                # writes /output/entry.txt
diff /output/entry.txt /tmp/lock4-run1.txt     # no differences
```

- Entry length: 989 characters, limit 1000. Pass.
- Deterministic: two argv-path runs byte-identical. Pass.
- Default path: `/output/entry.txt` written, identical to argv run.
  Pass.
- Dependencies: Python standard library only (`os`, `sys`).
