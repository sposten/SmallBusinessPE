# Contributing to The "Pro Enough" Guide to Starting a Small Business

Thanks for helping make this guide better! It's written for engineers, creators, and tradespeople starting a small business, so every fix you send helps someone who is just starting out.

## The quickest ways to help

- **Spotted a mistake but don't want to edit?** [Open an issue](../../issues/new/choose) and pick **Fact check**, **Typo or broken example**, or **Suggestion**. Quote the section number and the sentence.
- **Want to fix it yourself?** Send a pull request (below). Small, focused PRs get merged fastest.

## How to send a pull request

1. **Fork** this repository (the **Fork** button at the top right), or click the pencil icon on `pro-enough-small-business-guide.md` to edit it right in your browser; GitHub makes the fork for you.
2. **Edit only `pro-enough-small-business-guide.md`.** The `.html` and `.pdf` are generated from it, and the maintainer rebuilds them after merging, so please don't edit or commit them.
3. **One topic per PR.** "Fix the worked example in §12" is easy to review; "assorted changes" isn't.
4. **Explain the why** in the PR description. For a factual correction, link a source (official docs, a spec, a release note).
5. Open the pull request against `main`. The maintainer reviews every change; nothing reaches `main` without a pull request.

## What makes a great change

- **Accuracy first.** Every rule, fee, threshold or deadline you add or change needs a link to an official source: IRS.gov, SBA, FinCEN, the USPTO, the Department of Labor, or the state agency (Secretary of State or revenue department) that sets it. Say which tax year a figure applies to. If you change `code/set_aside.py`, say what you ran it on.
- **Keep the voice.** Friendly, practical, zero gatekeeping, a little playful. Plain-English explanations beat jargon.
- **Keep the structure.** One `#` title; `## Part N:` and `## Appendix X:` headings; sections numbered `### N.` straight through the guide. If you add a term, add it to the glossary (Appendix B) too.
- **Original words only.** Don't paste text from books, docs or blogs. Paraphrase in your own words and link the source in the PR.
- **Placeholder data only:** `example.com`, documentation IP ranges (`192.0.2.0/24`, `198.51.100.0/24`, `203.0.113.0/24`), obviously fake keys. Never real secrets, emails or phone numbers, and no real people's or businesses' details: examples stay fictional.

Markdown features you can use: tables, fenced code with a language tag, callouts (`> [!TIP]`, `> [!NOTE]`, `> [!CAUTION]`, `> [!WARNING]`), `> **Try It Yourself (N mins):**` exercise boxes, and ` ```mermaid ` diagrams.

## License of contributions

This guide is licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). By submitting a pull request you agree that your contribution is licensed under CC BY-SA 4.0 as part of the guide, and that you have the right to contribute it.

## Code of conduct

Be kind and assume good intent. Critique the text, not the person. The maintainer may close or lock discussions that aren't respectful.

The latest edition of every guide in the series is at [proenough.com/guides](https://proenough.com/guides/).
