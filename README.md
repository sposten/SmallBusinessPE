# SmallBusinessPE — The "Pro Enough" Guide to Starting a Small Business

A friendly, practical, zero-gatekeeping guide for engineers, creators and tradespeople turning a side project, app, consulting work or craft into a real US small business: from "is this a business?" through forming an LLC, taxes, contracts and the compliance calendar, with a fictional founder worked through her whole first year.

## Files in This Repository

- **[`pro-enough-small-business-guide.md`](pro-enough-small-business-guide.md)** — Full Markdown source (with Mermaid diagrams, tables, checklists and exercises).
- **[`pro-enough-small-business-guide.html`](pro-enough-small-business-guide.html)** — Standalone, offline, print-ready HTML handout.
- **[`pro-enough-small-business-guide.pdf`](pro-enough-small-business-guide.pdf)** — Ready-to-share PDF version.
- **[`figures/`](figures/)** — SVG figures and `make_figures.py`, the script that regenerates them.
- **[`code/set_aside.py`](code/set_aside.py)** — A standard-library Python estimated-tax and set-aside calculator (2026 federal figures, single filer): self-employment tax, QBI deduction, income tax, safe-harbor quarterly payments and a suggested set-aside percentage.

## What's Inside

1. **Part 1: Before You File Anything** — Why start a business (and a 90-second history of the LLC), business vs. hobby in the IRS's eyes, validating an idea cheaply, pricing your work without undercharging, and the free help (SBA, SCORE, SBDCs) and paid pros worth knowing.
2. **Part 2: Choosing and Building the Structure** — Sole proprietorship, single- and multi-member LLCs, partnerships, C-corps and the S-corp election; keeping the liability veil; naming, trademarks and DBAs; forming an LLC step by step with real state fee examples; the operating agreement; the EIN and the 2026 status of FinCEN BOI reporting.
3. **Part 3: Money, Taxes and Records** — Business banking and payment rails, bookkeeping (cash vs. accrual, chart of accounts, software), records and retention, sales and use tax after *Wayfair*, Schedule C, self-employment tax and the QBI deduction, quarterly estimates and the safe harbor, deductions, 1099s under the new thresholds, and self-employed retirement plans with 2026 limits.
4. **Part 4: Running the Business** — Invoicing and collections, cash-flow forecasting, client contract essentials, insurance, intellectual property, selling software and apps (D-U-N-S, store enrollment as an organization, privacy policies), and contractor vs. employee classification.
5. **Part 5: Priya Builds Lantern Lab LLC** — A seven-section running scenario: a fictional engineer validates an app and consulting business, forms a one-person LLC in a fictional state, gets an EIN, bank account and registrations, sends her first invoice, pays her first estimated taxes, launches on the App Store as an organization, and closes out her first year and filing season.
6. **Part 6: Keeping It Healthy** — The compliance calendar and good standing, "The business hit a snag, now what?" (non-paying clients, IRS and state notices, lost good standing, sales tax mistakes, commingled funds, scam compliance letters, bad contracts), and growing, changing or winding down properly.
7. **Appendix A:** Printable formation checklist, a fill-in compliance calendar, 2026 taxes at a glance, and a job-to-tool cheat sheet.
8. **Appendix B:** A–Z Glossary.
9. **Appendix C:** Where to Learn More (official sources, books, communities, practice and sibling guides).

> Not legal, tax or financial advice. US-first; states and cities differ, and tax figures change every year. Verify every number with the official source.

## Build

```bash
~/Claude/pe-guides-kit/.venv/bin/python ~/Claude/pe-guides-kit/build_guide.py pro-enough-small-business-guide.md
```

Regenerate the figures with `uv run --no-project --with numpy --with matplotlib python figures/make_figures.py`, and run the calculator with `python3 code/set_aside.py --profit 71000 --prior-tax 11400 --prior-agi 96000` (standard library only).

## Read It Online

The latest edition of every guide in the series is at **[proenough.com/guides](https://proenough.com/guides/)**.

## Suggest a Change

Corrections and improvements are welcome. [Open an issue](../../issues/new/choose) to flag a mistake, or send a pull request that edits `pro-enough-small-business-guide.md` (the HTML and PDF are rebuilt after merging). See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the details.

## License

© 2026 Sam Posten, ProEnough LLC. Licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (see [`LICENSE`](LICENSE)). You're free to read, print, share, and adapt it, including for classes and workshops, as long as you credit "Sam Posten, ProEnough LLC (proenough.com)" and share adapted versions under the same license.
