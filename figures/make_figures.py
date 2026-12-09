#!/usr/bin/env python3
"""Figures for The "Pro Enough" Guide to Starting a Small Business.

Run from the repo root (sandbox off):
  uv run --no-project --with numpy --with matplotlib python figures/make_figures.py
All numbers are the guide's fictional examples (Priya / Lantern Lab LLC),
computed with code/set_aside.py and 2026 federal figures. Not market data.
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "code"))
from set_aside import estimate, se_tax  # noqa: E402

BLUE, RED, GREEN, INK = "#2563eb", "#dc2626", "#16a34a", "#0f172a"
AMBER, GRAY, PURPLE = "#d97706", "#94a3b8", "#7c3aed"
plt.rcParams.update({
    "svg.fonttype": "none", "font.size": 11, "axes.edgecolor": INK,
    "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
    "axes.spines.top": False, "axes.spines.right": False,
    "font.family": "sans-serif", "figure.facecolor": "white",
})
money_k = matplotlib.ticker.FuncFormatter(lambda v, _: f"${v/1000:,.0f}k")
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def save(fig, name):
    fig.tight_layout()
    fig.savefig(HERE / name, format="svg")
    plt.close(fig)
    print("wrote", name)


def fig01_billable_hours():
    """From 2,080 job hours to ~1,100 billable hours, and the rate that implies."""
    stages = [("Paid hours\nat a job", 2080), ("Minus holidays,\nvacation, sick", 1840),
              ("Minus sales,\nadmin, learning", 1300), ("Realistic\nbillable", 1100)]
    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(6.8, 3.6), gridspec_kw={"width_ratios": [1.5, 1]})
    labels, hours = zip(*stages)
    colors = [GRAY, GRAY, GRAY, BLUE]
    ax.barh(range(len(hours))[::-1], hours, color=colors)
    for i, h in enumerate(hours):
        ax.text(h + 30, len(hours) - 1 - i, f"{h:,}", va="center", color=INK)
    ax.set_yticks(range(len(hours))[::-1], labels)
    ax.set_xlabel("Hours per year")
    ax.set_xlim(0, 2500)
    salary_rate = 100_000 / 2080
    solo_rate = (100_000 + 12_000 + 18_000) / 1100
    ax2.bar(["Salary\n÷ 2,080", "Pay + costs\n÷ 1,100"], [salary_rate, solo_rate], color=[GRAY, RED])
    for x, v in enumerate([salary_rate, solo_rate]):
        ax2.text(x, v + 3, f"${v:,.0f}/hr", ha="center", color=INK)
    ax2.set_ylabel("Hourly rate")
    ax2.set_ylim(0, 140)
    ax2.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"${v:,.0f}"))
    save(fig, "fig01_billable_hours.svg")
    return salary_rate, solo_rate


def fig02_scorp_compare():
    """Payroll-tax-only comparison, default LLC vs S-corp, with assumed extra costs."""
    profits = np.arange(30_000, 200_001, 2_000)
    salary_cap, extra_cost = 65_000, 2_500
    llc = np.array([se_tax(p) for p in profits])
    scorp = np.array([0.153 * min(p, salary_cap) + extra_cost for p in profits])
    cross = next(p for p, a, b in zip(profits, llc, scorp) if b < a)
    fig, ax = plt.subplots(figsize=(6.5, 3.5))
    ax.plot(profits, llc, color=BLUE, lw=2.5, label="Default LLC: self-employment tax")
    ax.plot(profits, scorp, color=RED, lw=2.5, label="S-corp: payroll tax on salary + \\$2,500 costs")
    ax.axvline(cross, color=GRAY, ls="--", lw=1)
    ax.text(cross + 4_000, 21_000, f"crossover ≈ ${cross/1000:,.0f}k", color=INK)
    ax.xaxis.set_major_formatter(money_k)
    ax.yaxis.set_major_formatter(money_k)
    ax.set_xlabel("Business profit")
    ax.set_ylabel("Payroll-type taxes + costs")
    ax.legend(frameon=False, loc="upper left")
    save(fig, "fig02_scorp_compare.svg")
    return cross


def fig03_where_profit_goes():
    r = estimate(71_000)
    state = 0.04 * r["agi"]
    keep = 71_000 - r["se_tax"] - r["income_tax"] - state
    parts = [("Self-employment tax", r["se_tax"], RED), ("Federal income tax", r["income_tax"], AMBER),
             ("State tax (made-up 4%)", state, PURPLE), ("Priya keeps", keep, GREEN)]
    fig, ax = plt.subplots(figsize=(6.5, 2.6))
    left = 0
    for name, v, c in parts:
        ax.barh([0], [v], left=left, color=c, label=f"{name}: ${v:,.0f}")
        if v > 4_000:
            ax.text(left + v / 2, 0, f"${v/1000:,.1f}k", ha="center", va="center", color="white", fontsize=11)
        left += v
    ax.set_xlim(0, 71_000)
    ax.set_yticks([])
    ax.xaxis.set_major_formatter(money_k)
    ax.set_xlabel("Priya's 2026 net profit: $71,000")
    ax.spines["left"].set_visible(False)
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.45), ncol=2, fontsize=10)
    save(fig, "fig03_where_profit_goes.svg")
    return r, state, keep


# Priya's 2026 cash receipts by month (cash basis); totals match the guide.
CONSULT = [0, 0, 6750, 3750, 9750, 3750, 9750, 9750, 6250, 6750, 6250, 9750]
APP = [0, 0, 0, 0, 0, 600, 900, 1100, 1200, 1400, 1500, 1700]
WEB = [0, 0, 0, 0, 800, 400, 400, 300, 400, 400, 400, 500]
EXPENSES = [4885, 886, 2086, 286, 286, 286, 286, 286, 1486, 286, 286, 285]   # cash out
assert sum(CONSULT) == 72_500 and sum(APP) == 8_400 and sum(WEB) == 3_600
assert sum(EXPENSES) == 11_630   # 13,500 minus home office (1,000) and mileage (870)


def fig04_estimates_vs_liability():
    receipts = np.array(CONSULT) + np.array(APP) + np.array(WEB)
    profit_cum = np.cumsum(receipts) - np.cumsum(EXPENSES) - (1870 / 12) * np.arange(1, 13)
    total = estimate(71_000)["total"]
    liability = np.clip(profit_cum / 71_000, 0, None) * total
    pay_months = [3.5, 5.5, 8.5, 12.5]   # Apr 15, Jun 15, Sep 15, Jan 15
    x = np.arange(1, 13)
    fig, ax = plt.subplots(figsize=(6.5, 3.5))
    ax.plot(x, liability, color=RED, lw=2.5, marker="o", label="Tax building up on profit so far")
    steps_x = [0] + [m for m in pay_months for _ in (0, 1)] + [13.2]
    paid, steps_y = 0, [0]
    for m in pay_months:
        steps_y.append(paid)
        paid += 2_850
        steps_y.append(paid)
    steps_y.append(paid)
    ax.plot(steps_x, steps_y, color=BLUE, lw=2.5, label="Safe-harbor payments ($2,850 each)")
    ax.annotate(f"≈ ${total - 11_400:,.0f} due\nwith the return", xy=(12.6, (total + 11_400) / 2),
                xytext=(9.0, 15_500), arrowprops={"arrowstyle": "->", "color": INK}, color=INK)
    ax.set_xticks(list(range(1, 13)) + [13], MONTHS + ["Jan\n'27"], fontsize=9)
    ax.set_xlim(0.5, 13.4)
    ax.yaxis.set_major_formatter(money_k)
    ax.set_ylabel("Cumulative federal tax")
    ax.legend(frameon=False, loc="upper left")
    save(fig, "fig04_estimates_vs_liability.svg")
    return total


def fig05_runway():
    receipts = np.array(CONSULT) + np.array(APP) + np.array(WEB)
    draws = [0, 0, 2000, 2500, 3500, 3500, 3500, 3500, 3500, 3500, 3500, 3500]
    fed = {4: 2850, 6: 2850, 9: 2850}
    state_est = {4: 700, 6: 700, 9: 700}
    op, tax = 6_000.0, 0.0
    op_hist, tax_hist = [], []
    for m in range(1, 13):
        r = receipts[m - 1]
        op += r - EXPENSES[m - 1] - draws[m - 1]
        set_aside = 0.26 * r
        op -= set_aside
        tax += set_aside
        due = fed.get(m, 0) + state_est.get(m, 0)
        if due > tax:                 # April: top up from operating cash
            op -= due - tax
            tax = due
        tax -= due
        op_hist.append(op)
        tax_hist.append(tax)
    x = np.arange(1, 13)
    fig, ax = plt.subplots(figsize=(6.5, 3.5))
    ax.plot(x, op_hist, color=BLUE, lw=2.5, marker="o", label="Operating checking (month end)")
    ax.plot(x, tax_hist, color=AMBER, lw=2.5, marker="s", label="Tax savings (after payments)")
    ax.axhline(0, color=INK, lw=0.8)
    low = int(np.argmin(op_hist))
    ax.annotate(f"low point: ${op_hist[low]:,.0f}", xy=(low + 1, op_hist[low]),
                xytext=(low + 2.2, op_hist[low] + 3_500), arrowprops={"arrowstyle": "->", "color": INK})
    ax.set_xticks(x, MONTHS)
    ax.yaxis.set_major_formatter(money_k)
    ax.set_ylabel("Balance")
    ax.legend(frameon=False, loc="upper left")
    save(fig, "fig05_runway.svg")
    return op_hist, tax_hist


def fig06_compliance_calendar():
    """A month grid of Priya's deadlines (federal real; Westland/Riverton fictional)."""
    events = {
        "Jan": ["Q4 estimate (15th)", "Annual report*", "1099-NEC (31st)", "Sales tax Q4*", "Agent + permit*"],
        "Feb": ["Receive 1099s"],
        "Mar": ["S-corp election\ndeadline (15th)"],
        "Apr": ["Q1 estimate (15th)", "Form 1040 (15th)", "Sales tax Q1*"],
        "May": [], "Jun": ["Q2 estimate (15th)"],
        "Jul": ["Sales tax Q2*"], "Aug": [],
        "Sep": ["Q3 estimate (15th)"], "Oct": ["Sales tax Q3*", "Insurance renews*"],
        "Nov": [], "Dec": ["Year-end books", "Collect W-9s"],
    }
    color_for = lambda e: (AMBER if "*" in e else BLUE if any(k in e for k in ("estimate", "1040", "1099", "S-corp")) else GREEN)
    fig, axes = plt.subplots(3, 4, figsize=(7.0, 5.6))
    for ax, m in zip(axes.flat, MONTHS):
        ax.set_xticks([]), ax.set_yticks([])
        for sp in ax.spines.values():
            sp.set_visible(True)
            sp.set_color(GRAY)
        ax.set_title(m, fontsize=11, color=INK, loc="left")
        for i, e in enumerate(events[m]):
            ax.text(0.04, 0.86 - i * 0.19, e, transform=ax.transAxes, fontsize=8.5,
                    color="white", va="top",
                    bbox={"boxstyle": "round,pad=0.2", "fc": color_for(e), "ec": "none"})
    fig.text(0.01, 0.005, "Blue = federal (real dates).  Amber* = state/local (fictional Westland and Riverton).  "
             "Green = good habits.", fontsize=8.5, color=INK)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(HERE / "fig06_compliance_calendar.svg", format="svg")
    plt.close(fig)
    print("wrote fig06_compliance_calendar.svg")


if __name__ == "__main__":
    print("rates", fig01_billable_hours())
    print("s-corp crossover", fig02_scorp_compare())
    r, state, keep = fig03_where_profit_goes()
    print("profit split", round(r["se_tax"]), round(r["income_tax"]), round(state), round(keep))
    print("total fed", round(fig04_estimates_vs_liability()))
    op, tax = fig05_runway()
    print("operating", [round(v) for v in op])
    print("tax savings", [round(v) for v in tax])
    fig06_compliance_calendar()
