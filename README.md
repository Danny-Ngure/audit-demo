# The audit demo — what this is and how to publish it

Four files. They are the link your Canonical Web Engineer letter needs, and the
sales asset for the audit work in `positioning.md`.

| File | What it is |
|---|---|
| `index.html` | The front door. **This is the URL you link to.** |
| `before.html` | A fictional practice site, seeded with real faults. |
| `audit.html` | The audit report — 12 findings, measured. |
| `after.html` | The same page remediated, re-measured clean. |

---

## Publish it in about ten minutes

1. Create a public GitHub repo called `audit-demo`.
2. Upload all five files (the four pages plus `_demo.css`) to the root.
3. Repo **Settings → Pages → Source: Deploy from a branch → main → / (root)** → Save.
4. Two minutes later it is live at
   `https://<your-username>.github.io/audit-demo/`

That URL goes in the Web Engineer letter, in your CV header, and in the cold
emails in `outreach-kit.md`.

---

## The numbers in the report are real

Every figure was measured on these exact pages in Chromium on 28 December 2026,
not estimated:

| Measure | Before | After |
|---|---|---|
| First Contentful Paint | 556 ms | 160 ms |
| DOMContentLoaded | 433 ms | 84 ms |
| Contrast failures (AA) | 8 of 22 | 0 of 22 |
| Images missing `alt` | 3 of 3 | 0 of 3 |
| Unlabelled form controls | 4 of 4 | 0 of 4 |
| Keyboard-unreachable controls | 1 | 0 |
| Heading-level skips | 1 | 0 |

If anyone asks how you measured: contrast from `getComputedStyle` through the
WCAG 2.x relative-luminance formula, structure counted from the live DOM,
timings from the Navigation Timing and Paint Timing APIs.

**Two honest limits are stated in the report itself, and you should repeat them
if asked rather than bluff:**

- These are **lab** timings, not Core Web Vitals. CWV is the 75th percentile of
  real field data over 28 days.
- **LCP and CLS could not be captured** in this environment, so no figures are
  given for them. The two layout-shift findings are raised from code inspection
  and labelled as such.

Saying that out loud is what separates someone who understands the subject from
someone repeating a Lighthouse score.

---

## The demo pages pass their own audit

They didn't at first. The first run on `index.html` found **4 contrast failures
at 3.05:1 and one heading-level skip**, and `audit.html` had **22 near-misses at
4.38–4.44:1** on tinted backgrounds. All fixed; both now measure **0 failures**,
lowest ratios 5.02:1 and 4.90:1.

Worth knowing, because it's a good interview answer: you ran the audit on your
own work and it failed, so you fixed it. That is more convincing than a demo
that was perfect first time, and it is true.

---

## If you want to extend it

The obvious next step is a real audit of a real site — which is what wins actual
clients. If you do that, follow the demo-labelling rule in `positioning.md`:
say plainly that it is unsolicited, do not publish it publicly with the
business named, and send it to them directly instead. An unsolicited audit
emailed to one owner is a gift. The same audit published is a liability.
