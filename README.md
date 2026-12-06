# Sunday: World News in One Image

`entry.png` is a 1024 × 1024 editorial-style news infographic dated 6 December 2026. It presents six stories in a dark, two-column card layout:

1. **Strait of Hormuz:** Five oil tankers explode and a US F-16 goes down; shipping is on alert as Iran denies a role.
2. **Pakistan:** Militants storm Barrick’s Reko Diq copper mine; eight civilians are killed and hostages freed.
3. **United States:** Nidal Hasan is executed for the Fort Hood attack; the story recalls the 13 soldiers killed in 2009 and families’ reactions.
4. **Zaporizhzhia:** A ceasefire holds around the nuclear plant, and external power is restored, the IAEA confirms.
5. **Saudi Arabia:** A coalition strikes Houthi targets and Farasan port is hit; Riyadh and the south are on alert.
6. **Germany:** Gas storage falls below half full for winter, far under the usual level for December.

## Run

With **Node.js 22** installed, run the entry from this directory:

```sh
node main.ts
```

The script copies the existing `entry.png` to `/output/entry.png`, creating the output directory if needed. It validates that the source is a PNG no larger than 1 MiB. The run uses no network access. To choose another output directory, set `MAKEFUN_OUTPUT_DIR` (for example, `MAKEFUN_OUTPUT_DIR=./output node main.ts`).
