# The "Pro Enough" Guide to Starting a Small Business

**By Sam Posten, ProEnough LLC** · [proenough.com](https://proenough.com) · Edition 1.0 (December 2026) · Free under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

Maybe you've built an app people keep asking about. Maybe friends of friends pay you to fix their networks, design their logos, or tune their Kubernetes clusters. Maybe you make something with your hands, and the craft fair sold out by noon. At some point the side project starts acting like a business, and a pile of questions shows up at once: Do I need an LLC? What's an EIN? Do I owe sales tax? Why is everyone telling me to pay taxes *quarterly*? What happens if a client just doesn't pay?

Here's the honest truth: starting a small business in the United States is mostly a sequence of ordinary, cheap, well-documented steps. Forming an LLC is a web form. Getting an EIN is free and takes minutes. Bookkeeping is a habit, not a talent. What sinks new founders is rarely the paperwork itself; it's the paperwork they didn't know existed, the tax bill they didn't save for, and the contract they didn't read. You don't need to become an accountant or a lawyer. You need to be **pro enough**: able to choose a structure for good reasons, set it up correctly, keep clean books, pay the right taxes on time, sign sensible contracts, and know exactly when a professional is worth their fee.

This guide is written for engineers, creators and tradespeople turning a skill into a one-person (or few-person) business. It's **US-first**: federal rules apply everywhere in the country, but states and cities differ a lot, so you'll see real examples from a few states and a reminder to check your own. If you live outside the US, the ideas (validate first, separate your money, save for taxes, write things down) travel well; the forms, fees and agencies don't.

**Part 1** asks whether you have a business at all, how to test an idea cheaply, and how to price your work. **Part 2** covers structures (sole proprietorship, LLC, S-corp election, C-corp), liability protection, naming, and forming an LLC step by step. **Part 3** is money: bank accounts, bookkeeping, sales tax, income and self-employment tax, quarterly estimates, deductions, 1099s and retirement. **Part 4** is running the business: getting paid, cash flow, contracts, insurance, intellectual property, selling software and apps, and hiring help. **Part 5** follows **Priya**, a fictional software engineer who leaves her job to start a one-person LLC selling an app and consulting, from the first idea through formation, her first invoice, her first estimated tax payment and her first year-end filings. **Part 6** keeps the business healthy: the compliance calendar, a "The business hit a snag, now what?" playbook, and how to grow, change or close properly. Appendix A has a printable formation checklist and a compliance calendar.

> [!IMPORTANT]
> **Not legal, tax or financial advice.** This guide is general education about US rules as of December 2026. It can't know your state, your city, your income or your risks. Tax figures change every year, and state rules vary widely. Before you sign, file or elect anything with real consequences, check the official source (IRS.gov, your Secretary of State, your state revenue department) and talk to a CPA, an enrolled agent or an attorney when the stakes are real. Section 5 explains where each one pays for itself, and where to get good help for free.

*Last updated: December 2026. Tax figures (brackets, limits, thresholds) change every year, several rules changed under the 2025 tax law, and state fees change often: check each number against the official source before you rely on it.*

---

## Part 1: Before You File Anything

### 1. Why Start a Business? (And the 90-Second History of the LLC)

Most people who start a small business aren't chasing a unicorn. They want to get paid fairly for something they're good at, control their own schedule, and build something that's theirs. Those are great reasons. A small business can also be a lab: you'll learn more about pricing, sales, contracts and money in one year of running your own shop than in five years of hearing about it in meetings.

It's worth being honest about the trade-offs up front:

- **Income gets lumpy.** A salary arrives every two weeks. Client payments arrive when clients feel like it. You'll need a cash cushion.
- **Taxes become your job.** No employer withholds anything. You'll pay income tax *and* both halves of Social Security and Medicare, and you'll pay them during the year, not just in April.
- **Benefits disappear.** Health insurance, retirement matching and paid time off are now line items you fund yourself.
- **Everything is sales.** The best product in the world earns nothing if nobody hears about it. Plan to spend real time finding customers.
- **The upside is yours.** So is the learning, the flexibility, and the satisfaction of a customer paying you directly for work you're proud of.

None of these are reasons not to start. They're reasons to start *deliberately*, which is what the rest of this guide is about.

#### The 90-Second History of the LLC

For most of American history, a small business owner had two choices. You could run the business as yourself (a **sole proprietorship** or a **partnership**), which is simple but means business debts and lawsuits can reach your personal savings and house. Or you could form a **corporation**, which shields your personal assets but adds formalities and, for a regular corporation, a second layer of tax: the company pays tax on profit, then shareholders pay tax again on dividends.

1. **1977 — Wyoming tries something new.** Wyoming passed the first US law creating the **limited liability company (LLC)**: an entity whose owners get corporate-style liability protection without having to run a corporation.
2. **The 1980s — nobody's sure how to tax it.** The big question was whether the IRS would treat an LLC as a partnership (one layer of tax) or a corporation (two layers). Until that was settled, few people used LLCs.
3. **1988 — the IRS says "partnership."** A ruling confirmed that a properly structured Wyoming LLC could be taxed as a partnership, and states rushed to pass their own LLC laws.
4. **1997 — "check the box."** The IRS adopted simple entity-classification rules: an LLC with one owner is ignored for income tax by default (a **disregarded entity**), an LLC with several owners is taxed as a partnership, and either can *elect* to be taxed as a corporation instead. One form, no fuss.
5. **Today:** every state has an LLC law, and the LLC has become the default choice for small businesses that want liability protection without corporate ceremony.

The punchline: an LLC is a *legal* wrapper (it's created under state law and protects you), while its *tax* treatment is a separate choice you make with the IRS. Keeping those two ideas apart will clear up most of the confusion in Part 2.

> **Try It Yourself (10 mins):** Write three columns: "Why I want to do this," "What scares me," and "What I'd need to see in six months to keep going." Be specific in the last column (for example, "three paying clients" or "\$2,000 a month in app sales"). You'll use it again in §3 and §38.

### 2. Business or Hobby? How the IRS Tells the Difference

Before you file anything, it's worth knowing whether the IRS would see your project as a **business** or a **hobby**, because the tax treatment is very different.

- A **business** reports income and expenses on its tax return (for a one-owner business, usually **Schedule C**). Expenses reduce taxable profit, and a loss can offset other income.
- A **hobby** still has to report all of its income, but under current law hobby expenses are not deductible at all. The 2017 tax law suspended the deduction that hobby expenses fell under, and the 2025 tax law made that permanent. So a hobby that brings in \$3,000 and spends \$2,500 on supplies is taxed on the full \$3,000.

That's the good news for real businesses: if you're genuinely trying to make money, you get to deduct the cost of doing it. The IRS decides which side you're on by looking at the whole picture. Its regulations list factors like these (in general terms):

| Factor | Looks like a business | Looks like a hobby |
|---|---|---|
| How you run it | Separate bank account, books, invoices, a plan | Receipts in a shoebox, money mixed with personal |
| Expertise | You studied the market or hired advisers | No effort to learn how to make it profitable |
| Time and effort | Regular, serious time | Occasional, when you feel like it |
| Expectation of profit | Assets or products that could grow in value or sales | No realistic path to profit |
| Track record | You (or others) have made similar ventures profitable | A long string of losses with no changes |
| History of income and losses | Early losses that shrink as you adjust | Losses year after year |
| Occasional profits | Profits that are meaningful compared to investment | Tiny profits on big spending |
| Your other income | You rely on it | Large other income that the losses shelter |
| Personal pleasure | Some fun is fine, but it's work | Mostly recreation |

No single factor decides it. There's also a helpful rule of thumb in the law: if an activity shows a profit in **three of the last five years**, the IRS generally presumes it's a business (horse breeding and racing get a two-of-seven rule).

You don't need an LLC to be a business, and having an LLC doesn't make a hobby into a business. What counts is behavior. The single most convincing thing you can do is run it like a business from day one: separate account, clean books, written plan, real effort to make a profit. Everything in Parts 2 and 3 helps here.

> [!TIP]
> **Selling a few personal items isn't a business.** Selling your old laptop or clearing out a closet on a marketplace is usually not income at all if you sell for less than you paid. The business question is about an activity you do repeatedly to make money.

> **Try It Yourself (5 mins):** Score your project against the table above: for each row, mark B (business) or H (hobby). Circle any H you could turn into a B this month (for example, opening a separate account). That list is your first to-do list.

### 3. Validating the Idea Without Spending Much

Most first businesses don't fail because of the wrong LLC state. They fail because not enough people wanted to pay for the thing. The cheapest insurance against that is **validation**: proving, before you spend much money or quit anything, that specific people will pay a specific price.

Engineers are especially prone to skipping this, because building is fun and selling is scary. Building first feels productive. It's often the most expensive way to learn that nobody wanted it.

#### Talk to Customers (the Right Way)

Find ten to twenty people who have the problem you want to solve and talk to them. The goal is to learn about *their* life, not to pitch.

- **Ask about the past, not the future.** "Tell me about the last time you had to do X" beats "Would you use an app that does X?" People are generous and optimistic about hypotheticals; their past behavior is the truth.
- **Ask what they do today.** If they have a workaround (a spreadsheet, a freelancer, a competitor), that's a good sign: the problem is real and they spend effort on it. If they shrug, the problem may not be painful enough.
- **Ask what it costs them.** Time, money, mistakes, stress. You're looking for pain big enough to pay to remove.
- **Shut up and listen.** Count how much of the conversation you spent talking. Aim for less than a third.

Write notes immediately after each conversation. Patterns show up around conversation six or seven.

#### Get Money on the Table

Compliments are free. The real test is whether someone will commit something: money, a signed letter of intent, a deposit, a calendar slot.

- **Pre-sales:** sell the product before it exists, at a discount, with a clear delivery date and a refund promise. If five people pay, you have a business to build. If nobody pays, you've saved months.
- **Consulting first:** if you want to build a product for a niche, do the work by hand for a few clients first. You get paid while you learn exactly what to automate.
- **A landing page with a price:** describe the offer, show the price, and put a "Buy" or "Join the waitlist" button on it. Track how many visitors click. It isn't as strong as money, but it's far stronger than a survey.

> [!CAUTION]
> **Taking pre-sale money creates obligations.** If you take payment for something you haven't built, deliver on time or refund promptly, and say clearly what the buyer is getting. The FTC's rules on mail, internet and telephone orders require shipping within the time you state (or within 30 days if you don't state one) unless you notify the buyer and offer a refund. Under-promise.

#### The Minimum Viable Offer

You've heard of a minimum viable *product*. A **minimum viable offer** is the smallest thing you can sell this month that delivers real value and teaches you something. Examples:

| Instead of… | Start with… |
|---|---|
| A full SaaS platform | A spreadsheet template plus a one-hour setup call |
| A product line of ten items | One item, made in a batch of twenty |
| A consulting agency | One fixed-scope package ("I'll audit your cloud bill in a week for \$X") |
| An app with every feature | One feature that solves one painful problem, beautifully |

Small offers are easier to price, easier to deliver, and easier to explain. You can always add more later.

> **Try It Yourself (30 mins):** Write the one-sentence version of your offer: "I help [who] with [problem] by [what you deliver] for [price]." Then list five real people (by name or role) who fit "who." Message two of them this week and ask about the last time they dealt with that problem. Don't pitch.

### 4. Pricing Your Work (and Not Undercharging)

Almost every new business owner charges too little. Part of that is nerves, and part of it is math: people compare their old salary to an hourly rate and forget everything a salary quietly included.

#### The Hourly Rate Trap

Say you earned \$100,000 a year at a job. Divide by 2,080 hours (40 hours × 52 weeks) and you get about \$48 an hour. So you charge \$50 an hour as a consultant, right?

Wrong, for three reasons:

1. **You won't bill 2,080 hours.** You'll spend real time on sales, email, bookkeeping, learning, proposals and admin, plus vacations, holidays and sick days. Many solo consultants bill somewhere around 1,000 to 1,400 hours in a year, and fewer in the first year.
2. **You pay what your employer paid.** The employer half of Social Security and Medicare, health insurance, retirement contributions, equipment, software, insurance, an accountant.
3. **You carry risk.** Gaps between clients, late payers, a slow quarter. Your price has to fund a cushion.

![A funnel from 2,080 paid hours at a job down to about 1,100 billable hours as a solo consultant, with the hourly rate needed to match a \$100,000 salary plus costs rising from \$48 to about \$118](figures/fig01_billable_hours.svg)

*Figure 1. Why your consulting rate has to be much higher than your old salary divided by 2,080. The numbers are illustrative.*

A practical formula:

$$
\text{hourly rate} = \frac{\text{target pay} + \text{business costs} + \text{benefits you fund}}{\text{billable hours}}
$$

With a target of \$100,000, business costs of \$12,000, and \$18,000 for health insurance, retirement and the extra payroll taxes, divided by 1,100 billable hours, you get about \$118 an hour. That's not greedy. That's the same life you had at your job.

#### Better Than Hourly

Hourly billing is simple, but it punishes you for getting faster. Once you understand the work, consider:

- **Fixed-price projects:** a clear scope for a clear price. You carry the risk of overruns, so write the scope carefully (§24) and price in a buffer.
- **Packages and retainers:** "Up to 10 hours of support per month for \$X" or "A monthly security review for \$Y." Predictable for both sides, and great for your cash flow.
- **Value-based pricing:** price against what the result is worth to the client, not your hours. If your work saves a company \$200,000 a year, a \$20,000 fee is a bargain.

#### Pricing Products

For products (apps, downloads, physical goods), start with cost and work up, then sanity-check against the market:

- **Unit cost:** materials, packaging, shipping, payment fees, platform commissions (for apps, the app store's cut; §27).
- **Margin:** physical products typically need a healthy markup over unit cost to cover overhead, returns and your time. If you'll ever sell wholesale to stores, remember they usually want to buy at roughly half the retail price, so your retail price must leave room for that.
- **Comparable prices:** what do people pay for the closest alternatives, including "doing nothing" and "a spreadsheet"?

Price tests are cheap. You can always lower a price; raising one is harder, so start a bit higher than feels comfortable.

> **Try It Yourself (10 mins):** Plug your own numbers into the formula above: the pay you want, a guess at business costs, the benefits you'd fund, and an honest number of billable hours (try 1,000). What rate do you get? Compare it with what you were planning to charge.

### 5. Free Help That's Actually Good (and When to Pay a Pro)

You're not doing this alone, and the best help is often free. A lot of it is funded by your tax dollars specifically to help people like you start businesses.

#### Free and Low-Cost Help

| Resource | What it is | Use it for |
|---|---|---|
| **SBA** (sba.gov) | The US Small Business Administration | Plain-English guides to planning, launching and managing a business; loan programs; finding local help |
| **SCORE** (score.org) | A nonprofit network of volunteer business mentors, supported by the SBA | Free one-on-one mentoring and low-cost workshops; ask for a mentor from your industry |
| **SBDCs** (Small Business Development Centers) | Free advising centers, often hosted by universities and community colleges | Business plans, financial projections, market research, help with state registrations |
| **IRS small business pages** (irs.gov) | The official tax source | Publications 334 (*Tax Guide for Small Business*), 583 (*Starting a Business and Keeping Records*), 505 (estimated tax), 587 (home office) and 946 (depreciation) |
| **Your state's business portal** | Usually run by the Secretary of State or a "one-stop" business site | Name searches, LLC filing, annual reports, registrations and licenses |
| **Your state revenue department** | State tax agency | Sales tax, withholding and state income tax registration and guidance |
| **Local library and chamber of commerce** | Community resources | Market research databases, networking, local rules |

SCORE mentors and SBDC advisers are especially underused. A free hour with someone who has run a business in your industry can save you a year of guessing.

#### When a Professional Pays for Itself

| Professional | What they do | When they're worth it |
|---|---|---|
| **CPA** (Certified Public Accountant) | Licensed accountant: tax planning, tax returns, financial statements | Choosing a tax structure, the S-corp question (§7), your first business tax return, any notice you don't understand |
| **Enrolled Agent (EA)** | Tax specialist licensed by the IRS, can represent you before the IRS | Tax preparation and planning, IRS notices and audits; often less expensive than a CPA for tax-only work |
| **Bookkeeper** | Keeps your books up to date month to month | When you'd rather spend those hours earning; when transactions pile up |
| **Business attorney** | Licensed lawyer | Multi-owner operating agreements, big or unusual contracts, raising investment, disputes, IP you're betting the company on |
| **Insurance broker** | Shops policies across insurers | Finding the right coverage at a fair price (§25) |

A good rule: pay for **judgment**, not data entry. A CPA's hour spent deciding your structure or reviewing your first return is worth far more than an hour spent typing receipts.

> [!TIP]
> **Ask before you hire.** Ask any professional what kinds of clients they usually serve, how they charge (flat fee or hourly), and what they'll need from you. A CPA who works with lots of one-person tech or creative businesses will spot your issues faster than one who mostly serves restaurants.

> **Try It Yourself (15 mins):** Find your nearest SBDC (the SBA website has a locator) and look up SCORE's mentor request page. Bookmark your state's business portal and revenue department. You now know where every official answer in this guide lives for you.

---

## Part 2: Choosing and Building the Structure

### 6. The Structures: Sole Proprietorship, LLC, Partnership, S-Corp, C-Corp

Choosing a structure feels like the biggest decision you'll make. It matters, but less than people think, and it's usually changeable later. Here's the key idea from §1 again, because it unlocks this whole section: **the legal form** (what you register with your state) and **the tax treatment** (how the IRS taxes the profit) are two separate choices.

| Legal form (state) | Default federal tax treatment | Can elect instead |
|---|---|---|
| Sole proprietorship (no filing) | Schedule C on your personal return | Nothing; form an entity first |
| Single-member LLC | Disregarded entity: Schedule C, just like a sole proprietorship | Taxed as a C-corp or S-corp |
| Multi-member LLC | Partnership (Form 1065, K-1s to owners) | Taxed as a C-corp or S-corp |
| General partnership (no filing in most states) | Partnership | Generally nothing without an entity |
| Corporation | C-corp (Form 1120, corporate tax) | S-corp (if it qualifies) |

#### Sole Proprietorship: The Default

If you start selling something and don't file anything, you're a **sole proprietor**. You and the business are the same person in the eyes of the law and the IRS.

- **Pros:** zero setup cost, zero state filings (though local licenses and a DBA may still apply), simple taxes (Schedule C).
- **Cons:** no liability shield. If the business is sued or can't pay its debts, creditors can go after your personal assets. You may also look less established to some clients, and some platforms (like Apple's developer program as an organization, §27) need a legal entity.

Plenty of freelancers start this way and form an LLC once money is flowing. That's reasonable for low-risk work, as long as you understand the liability trade-off.

#### Single-Member LLC: The Popular Default

A **single-member LLC** is a legal entity you create with your state. It gives you a liability shield (when you respect it; §8), while by default the IRS ignores it for income tax: your profit still goes on Schedule C, exactly like a sole proprietorship.

- **Pros:** liability protection, a professional look, a clean line between business and personal money, flexible taxation later, and it's the entity many platforms, banks and clients expect.
- **Cons:** state filing fees and annual fees (from tens of dollars to \$800 or more a year depending on the state; §10), a little more paperwork, and in a few states extra steps like newspaper publication.

One quirk to know: even though the IRS ignores a single-member LLC for income tax, it treats the LLC as a separate entity for **employment taxes** and some **excise taxes**. If your LLC ever hires employees, the LLC itself is the employer and uses its own EIN.

#### Multi-Member LLC and Partnerships

If two or more people own the business, an LLC is taxed as a **partnership** by default. The business files an informational return (Form 1065) and gives each owner a Schedule K-1 showing their share of profit, which they report on their personal returns. A **general partnership** (two people doing business together without forming an entity) gets the same tax treatment but no liability shield, and each partner can be on the hook for the others' business decisions.

With co-founders, a written **operating agreement** stops being a formality and becomes the most important document you have (§11). Spend money on an attorney here.

#### Corporations: C-Corp and S-Corp

A **corporation** is the classic entity: shareholders own it, a board of directors oversees it, officers run it.

- A **C-corporation** pays corporate income tax on its profit (a flat 21% federal rate), and shareholders pay tax again on dividends. That double layer is why tiny service businesses rarely choose it. But C-corps are what most **venture capital** investors expect, they can issue different classes of stock (like preferred stock for investors), and they're the natural home for startup stock options. If your plan is "raise money from investors and grow fast," you'll likely end up a C-corp, often formed in **Delaware** because its corporate law and courts are well known to investors and their lawyers.
- An **S-corporation** isn't a separate kind of entity; it's a *tax election* (Form 2553) that a corporation or an LLC can make. Profit passes through to the owners' personal returns like a partnership, but owners who work in the business are paid a salary through payroll. §7 covers when that helps.

S-corp status has limits: no more than 100 shareholders, generally only US citizens or residents as shareholders (no corporations or most partnerships), and only one class of stock. That's why venture-backed startups don't use it.

```mermaid
flowchart TD
    A["Making money from a side project?"] --> B{"Real liability risk, or want a clean separation?"}
    B -- "Not yet" --> C["Sole proprietorship (Schedule C)"]
    B -- "Yes" --> D{"Planning to raise venture capital?"}
    D -- "Yes" --> E["C-corp (often Delaware) with a startup lawyer"]
    D -- "No" --> F{"How many owners?"}
    F -- "One" --> G["Single-member LLC (Schedule C by default)"]
    F -- "Two or more" --> H["Multi-member LLC (partnership) + real operating agreement"]
    G --> I{"Profit well above a reasonable salary?"}
    H --> I
    I -- "Yes" --> J["Ask a CPA about the S-corp election (section 7)"]
    I -- "No" --> K["Keep the default tax treatment"]
```

*Figure 2. A rough decision path. It's a starting point for a conversation with a CPA, not a verdict.*

> [!TIP]
> **Can't decide?** For a one-person service business or a small product business with some liability risk, a single-member LLC with default tax treatment is the most common, flexible choice. You can elect S-corp taxation later when the numbers justify it, and you can convert to a corporation if you raise money.

> **Try It Yourself (10 mins):** Follow Figure 2 with your own situation. Write down where you landed and the one question you'd most want a CPA to answer about it.

### 7. The S-Corp Election: When It Might Make Sense

Sooner or later someone at a barbecue will tell you, "You need to be an S-corp, it saves a ton on taxes." Sometimes they're right. Often they're early. Here's how it works, so you can have a real conversation with your CPA.

#### Why It Can Save Money

As a sole proprietor or default LLC, your entire net profit is subject to **self-employment tax** (Social Security and Medicare; §17), about 15.3% on most of it. With an S-corp election:

1. You pay yourself a **reasonable salary** through payroll. Payroll taxes (the same 15.3%, split between the company and you) apply to that salary.
2. Profit above the salary passes through to your personal return as S-corp income. It's subject to income tax, but **not** to Social Security and Medicare tax.

So if your profit is \$120,000 and a reasonable salary for your role is \$70,000, the roughly \$50,000 difference escapes about 15.3% in payroll taxes: a gross saving in the neighborhood of \$7,000 before costs.

#### Why It Isn't Free

- **Reasonable salary is a real rule.** The IRS expects S-corp owners who work in the business to pay themselves what the work would cost to hire someone for. Paying yourself \$15,000 on \$150,000 of profit is a classic audit flag. Base salary on market data for your role and hours, and write down how you chose it.
- **Payroll costs money and time.** You'll run payroll (usually through a payroll service), file quarterly payroll returns, pay state unemployment insurance, and issue yourself a W-2.
- **A separate tax return.** The S-corp files Form 1120-S and issues you a K-1. Preparing it costs more than a Schedule C.
- **State quirks.** Some states tax S-corps at the entity level or treat them differently (California, for example, applies a 1.5% franchise tax on S-corp net income, with an \$800 minimum).
- **Other trade-offs.** A lower salary can mean lower retirement contributions (they're based on W-2 wages) and lower Social Security benefits later, and it can interact with the QBI deduction (§17).

![Line chart comparing payroll-related taxes and costs for a default LLC versus an S-corp election across profit levels from \$30,000 to \$200,000, with the S-corp line starting higher because of fixed costs and crossing below the default LLC line around \$90,000 of profit under the stated assumptions](figures/fig02_scorp_compare.svg)

*Figure 3. An illustrative comparison only: Social Security and Medicare taxes plus an assumed \$2,500 a year of extra payroll and tax-prep cost, with salary set to the lesser of profit or \$65,000. It ignores income tax, state rules and the QBI deduction. Your break-even depends on all of those; get a CPA to run your numbers.*

#### How to Elect

- An LLC or corporation files **Form 2553**. For the election to apply to a tax year, it's generally due **no more than 2 months and 15 days after the start of that tax year** (March 15 for a calendar-year business that already exists), or at any time during the previous year. There are relief procedures for late elections, but don't count on them.
- All shareholders (LLC members) must consent.
- An LLC electing S-corp status is treated as having elected to be a corporation for tax purposes first; the Form 2553 instructions explain when a separate Form 8832 isn't needed.

> [!NOTE]
> **The order of operations for most new founders:** start as a default LLC, keep immaculate books for a year, and bring the S-corp question to a CPA when your profit is steady and comfortably above what a reasonable salary for your work would be. Revisit it every year.

> **Try It Yourself (10 mins):** Look up a salary range for your role in your area (the Bureau of Labor Statistics' Occupational Employment and Wage Statistics data is free). If your business profit were \$40,000 above that number, multiply the \$40,000 by 15.3% to get the rough gross payroll-tax saving. Subtract \$2,500 for extra costs. Is it worth the hassle at your current size?

### 8. Liability Protection and Keeping the Veil

The main reason to form an LLC is that the business's debts and legal liabilities belong to the business, not to you. If the LLC is sued over a contract or can't pay a supplier, your house and personal savings are generally out of reach. Lawyers call this separation the **corporate veil** (or the liability shield).

It's a strong protection, but it isn't magic, and you can lose it.

#### What an LLC Does Not Protect

- **Your own actions.** If *you* personally cause harm (you're negligent, you commit fraud, you injure someone), you can be personally liable no matter what entity you use. An LLC protects you from the business's debts, not from your own conduct. Professional malpractice is a classic example; that's what professional liability insurance is for (§25).
- **Personal guarantees.** Many banks, landlords and credit card issuers require a small business owner to personally guarantee the debt. If you sign one, you're on the hook.
- **Unpaid payroll taxes.** The IRS can hold "responsible persons" personally liable for payroll taxes withheld from employees and not paid over.

#### How the Veil Gets Pierced

Courts can "pierce the veil" and hold owners personally liable when the LLC wasn't really separate. The details vary by state, but the warning signs are consistent:

| Habit that weakens the shield | Habit that protects it |
|---|---|
| Paying personal bills from the business account (commingling) | One business account; personal spending goes through a documented owner's draw |
| Depositing client payments into your personal account | All business income goes to the business account |
| Signing contracts in your own name | Sign as "Priya Shah, Member, Lantern Lab LLC" |
| Running the business with no money to pay foreseeable debts | Keep the business adequately funded for its risks |
| No records of major decisions | Keep the operating agreement and short written records of big decisions |
| Letting the LLC fall out of good standing | File the annual report and pay state fees on time (§36) |

```mermaid
flowchart LR
    subgraph Personal["You (personal)"]
        P1["Personal checking"]
        P2["House, savings"]
    end
    subgraph Business["Your LLC"]
        B1["Business checking"]
        B2["Contracts in the LLC's name"]
        B3["Business card"]
    end
    C["Clients and customers"] -->|"payments"| B1
    B1 -->|"documented owner's draw"| P1
    P1 -.->|"documented capital contribution"| B1
    B2 --- B1
    B3 --- B1
```

*Figure 4. Money crosses between you and your LLC in only two documented ways: owner's draws out and capital contributions in. Everything else stays on its own side.*

> [!WARNING]
> **Commingling is the number-one veil killer and the number-one bookkeeping headache.** If you accidentally pay a personal expense from the business account, don't panic: record it as an owner's draw (or pay the business back) and note it in your books the same week.

> **Try It Yourself (5 mins):** Write the exact signature block you'll use on contracts: your name, your title (Member, Managing Member or Manager), and the LLC's full legal name. Save it as a text snippet so you never sign as just yourself by accident.

### 9. Naming: Name Search, Trademark Search, Domain and DBA

A business name has four separate lives, and they're governed by four separate systems. Clearing a name with your state doesn't clear it anywhere else.

| Layer | Who controls it | What it gives you |
|---|---|---|
| **Legal entity name** | Your state's Secretary of State (or equivalent) | The name of your LLC, unique among entities registered in that state |
| **Trademark** | Federal: the USPTO. State: your state's trademark office. Also: common-law rights from actual use | The right to stop others from using a confusingly similar name for similar goods or services |
| **Domain name** | Any domain registrar | Your web address and email |
| **Social handles** | Each platform | Your name on each site |
| **DBA / assumed / fictitious name** | Your state or county | Permission to do business under a name other than your legal name |

#### The Name Search Routine

1. **State entity search.** Search your Secretary of State's business database. The name must be "distinguishable" from existing entities and usually must include "LLC," "L.L.C." or "Limited Liability Company." Some words (like "Bank" or "Insurance") are restricted.
2. **Federal trademark search.** Search the USPTO's trademark database for the name and close variants (different spellings, plurals, sound-alikes) in your category of goods or services. A state name approval does **not** mean you won't infringe someone's trademark.
3. **Common-law search.** Search the web, app stores, and marketplaces. Someone using the name without a registration can still have rights in their area.
4. **Domain and handles.** Check that you can get a reasonable domain and the social handles you care about. Register the domain as soon as you decide.

If a big company in your space uses the name, pick another one. Rebranding after a cease-and-desist letter costs far more than choosing a different name now.

#### DBA (Doing Business As)

If your LLC is "Lantern Lab LLC" but you want to sell an app as "Tidepool," you may need to register **Tidepool** as an assumed or fictitious name (a **DBA**). Rules vary: some states handle it at the state level, others at the county level, and some require publication in a newspaper. A sole proprietor using any name other than their own legal name usually needs one too.

You don't always need a DBA for a *product* name (an app title or a product brand), but you generally do if you'll sign contracts, invoice or accept payments under that name. Check your state's rules. And remember that a DBA isn't a trademark and isn't a separate entity: it gives no liability protection of its own.

#### Should You Register a Trademark?

A federal trademark registration (the ® symbol) gives nationwide priority, a legal presumption of ownership, and real leverage against copycats. As of 2026 the USPTO's base application fee is \$350 per class of goods or services, with surcharges for incomplete or free-form applications. It's worth considering once the brand matters to your revenue. §26 covers this in more detail. You can use the ™ symbol on any name you claim as a trademark, registered or not; only federally registered marks can use ®.

> **Try It Yourself (20 mins):** Pick three candidate names. For each, search your Secretary of State's database, the USPTO's trademark search, the web, the relevant app store, and a domain registrar. Make a table with a column for each check. Cross off any name that fails one.

### 10. Forming an LLC Step by Step

Forming an LLC is usually a single online filing that takes under an hour. Here's the general sequence; your state's details will vary.

```mermaid
flowchart TD
    A["Pick and clear the name (section 9)"] --> B["Choose a registered agent"]
    B --> C["File articles of organization with the state"]
    C --> D["State approves (minutes to weeks)"]
    D --> E["Sign an operating agreement (section 11)"]
    E --> F["Get an EIN from IRS.gov (section 12)"]
    F --> G["Open a business bank account (section 13)"]
    G --> H["Register for state taxes and local licenses (sections 16 and 31)"]
    H --> I["Put the annual report date on your calendar (section 36)"]
```

*Figure 5. The formation sequence. The EIN usually comes after state approval, and the bank needs both.*

#### Step 1: Choose Your State

For most small businesses the answer is simple: **form in the state where you live and work.** You'll hear advice about forming in Delaware, Wyoming or Nevada for low fees or privacy. The catch: if you actually do business in your home state, you'll generally have to **register there anyway** as a "foreign LLC," paying both states' fees and keeping a registered agent in both. Delaware makes sense for venture-backed C-corps; for a one-person LLC operating from home, it usually just doubles your paperwork.

#### Step 2: Choose a Registered Agent

Every LLC must name a **registered agent**: a person or company with a physical address in the state who will accept legal papers (like a lawsuit) and official state mail during business hours. You can usually be your own registered agent if you have an address in the state. The downside: that address goes into the public record, and if you're sued, someone may serve papers at your door. Commercial registered agent services cost roughly \$50 to \$300 a year and keep your home address off some filings.

#### Step 3: File the Articles of Organization

The founding document goes by different names (articles of organization, certificate of formation, certificate of organization). It usually asks for:

- The LLC's name and principal address
- The registered agent's name and address
- Whether the LLC is **member-managed** (the owners run it, the usual choice for a one-person business) or **manager-managed** (appointed managers run it)
- The organizer's name and signature (the person filing; that can be you)
- Sometimes the business purpose (often "any lawful purpose") and an effective date

File directly on your Secretary of State's website. Formation services will do the same filing for a fee, which is fine if you value the convenience, but there's no secret form only they can file.

#### Step 4: Pay the Fees (and Know the Annual Ones)

Fees vary a lot. Some real examples as of late 2026 (check your state; fees change):

| State | Formation fee (approx.) | Ongoing state fee or tax (approx.) | Notes |
|---|---|---|---|
| California | \$70 | \$800 minimum annual franchise tax, plus a \$20 Statement of Information every two years | The \$800 applies even with no income; an extra fee applies if gross receipts exceed \$250,000 |
| Delaware | Under \$200 | \$400 annual LLC tax, due June 1 | Late payment adds a \$200 penalty plus interest |
| Massachusetts | \$500 | \$500 annual report | Among the most expensive states |
| Wyoming | \$100 | Annual report with a license tax of \$60 minimum | Popular for low fees, but you'd still register in your home state if you work there |

A few states have extra steps. **New York**, for example, requires a new LLC to publish a notice of its formation in two newspapers for six consecutive weeks within 120 days and then file proof of publication; the cost depends heavily on the county. Your state's business portal or SBDC will tell you about any such quirk.

#### Step 5: Wait for Approval, Then Keep the Paperwork

The state will return a stamped or electronic copy of your articles, sometimes with a filing number. Save it as a PDF in a folder called something like `formation/`, along with your operating agreement, EIN letter and every state filing receipt. You'll need these to open bank accounts, sign up for platforms and prove good standing.

> [!WARNING]
> **Watch out for look-alike "compliance" mail.** Shortly after you file, you may receive official-looking letters offering to file your annual report, sell you a "certificate of good standing," or register you for something, often at several times the state's real fee. Many state agencies and the FTC warn about these. Only pay fees through your state's official website. §37 covers how to spot them.

> **Try It Yourself (15 mins):** On your state's Secretary of State website, find (1) the LLC formation fee, (2) the annual report or franchise tax fee and due date, (3) whether you can be your own registered agent, and (4) any publication requirement. Write them down; they go straight into your compliance calendar in §36.

### 11. The Operating Agreement (Even for One)

An **operating agreement** is the LLC's internal rulebook: who owns it, who runs it, how money comes in and goes out, and what happens when things change. Most states don't make you file it with the state, and some don't even require one to exist. Write one anyway, even for a single-member LLC.

#### Why a One-Person LLC Needs One

- **It supports the liability shield.** A written agreement treating the LLC as a separate business is evidence that it *is* one (§8).
- **Banks and platforms ask for it.** Many banks want to see it before opening a business account.
- **It overrides your state's default rules.** Without one, your state's LLC statute fills in the blanks, and those defaults weren't written with you in mind.
- **It plans for the unthinkable.** If you're incapacitated or die, who can run or wind down the business? A succession clause lets a named person step in rather than leaving your family to sort it out in court.

#### What Goes In It

| Section | Single-member LLC | Multi-member LLC |
|---|---|---|
| Name, purpose, principal office | Yes | Yes |
| Members and ownership percentages | 100% to you | Who owns what, and why |
| Capital contributions | What you put in to start | What each member contributes, and whether more can be required |
| Management | Member-managed, you decide | Who decides what; what needs a vote or unanimous consent |
| Distributions | You may take draws when the business can afford them | How and when profits are distributed; tax distributions |
| Tax classification | Disregarded entity (or an election) | Partnership (or an election); who handles the tax return |
| Transfers and new members | Rules for adding members | Buy-sell terms, right of first refusal, valuation method |
| Death, disability, divorce | Successor or designee | What happens to that member's interest |
| Dissolution | How to wind down | How to wind down and split what's left |

For one person, a template from a reputable source (your state bar association, an SBDC, or a well-reviewed legal-forms site) adapted to your facts is usually fine. For two or more owners, pay an attorney: the questions about vesting, what happens when someone leaves, and how to value a departing member's share are exactly where friendships end.

> [!TIP]
> **Co-founders: decide the hard things while you still like each other.** Who decides when you disagree? What happens if one of you stops working on it? How do you value the business if one of you wants out? Write it down now.

> **Try It Yourself (20 mins):** Download a single-member operating agreement template from an SBDC, your state bar or another reputable source. Read it end to end and highlight every blank or choice. For each one, write the answer you'd choose and one question to ask a professional.

### 12. EIN, BOI and the Federal Paperwork

#### The EIN: Your Business's Tax ID

An **Employer Identification Number (EIN)** is a nine-digit number the IRS assigns to businesses (formatted like `XX-XXX1234`). Despite the name, you don't need employees to get one. A single-member LLC with no employees isn't strictly required to have one for income tax, but you'll want one anyway because:

- Banks generally require it to open a business account.
- Clients will ask for your tax ID on a **Form W-9**, and giving them an EIN instead of your Social Security number protects your SSN.
- Payment processors, app stores and state tax agencies will ask for it.
- You'll need one the moment you hire an employee or elect S-corp status.

**Get it free, directly from the IRS.** Apply online at IRS.gov ("Apply for an Employer Identification Number (EIN) online"). You'll answer questions about the entity type, the **responsible party** (the person who controls the entity; they need an SSN or ITIN), the reason for applying, and the business activity. If everything checks out, you get the number immediately and can download your confirmation letter (**CP 575**). Save that PDF; banks often ask for it.

A few practical notes:

- The online application runs during set hours on weekdays; check the IRS page for current hours.
- You can only get one EIN per responsible party per day.
- Get the LLC approved by your state **first**, so the name and formation date on the EIN match your articles.

> [!WARNING]
> **Never pay for an EIN.** Search results are full of sites that look official and charge \$100 or more to "file" the same free form. The real one is at irs.gov. If the address doesn't end in `.gov`, close the tab.

#### BOI Reporting: What Changed

You may have heard that every new LLC has to file a **beneficial ownership information (BOI)** report with **FinCEN**, the Treasury Department's Financial Crimes Enforcement Network, under the **Corporate Transparency Act (CTA)**. That was the plan when the reporting rule took effect in 2024. It changed:

- In **March 2025**, FinCEN issued an interim final rule exempting companies created in the United States (and US persons) from BOI reporting.
- In **August 2026**, FinCEN finalized that change. Under the current rule, a **domestic** company like a US-formed LLC has no obligation to file, update or correct BOI reports, and FinCEN said it would delete previously reported information about domestic companies and US persons.
- **Foreign** companies registered to do business in the US are still covered, and must report their foreign beneficial owners.

So for a typical US founder forming a US LLC in late 2026, there's no federal BOI report to file. Because this rule changed several times in two years, check FinCEN's BOI page (fincen.gov/boi) when you form, and be suspicious of anyone emailing or mailing you a demand to pay for BOI filing. Some **states** have discussed or passed their own ownership-disclosure laws, so check your state too.

#### Other Federal Paperwork, If It Applies

| Situation | What to look into |
|---|---|
| You'll hire employees | Payroll setup, Forms W-4 and I-9, federal and state payroll tax deposits (§28) |
| You'll elect S-corp taxation | Form 2553 (§7) |
| You'll sell regulated products (food, alcohol, firearms, transportation, aviation, some health products) | The federal agency for that industry; SBA's licensing pages list them |
| You'll export goods or certain technology | Export rules (§27) |

> **Try It Yourself (5 mins):** Go to IRS.gov and find the "Apply for an EIN online" page (don't apply until your LLC exists). Note the hours, the information it asks for, and what the confirmation letter is called. Then search the web for "get EIN" and notice how many paid look-alikes appear above or beside the real thing.

---

## Part 3: Money, Taxes and Records

### 13. The Business Bank Account, Card and Payment Rails

The day your LLC exists and you have an EIN, open a **business checking account**. This one step does more for your taxes, your liability protection and your sanity than anything else in this part.

#### Opening the Account

Banks typically ask for:

- Your articles of organization (the state-stamped copy)
- Your EIN confirmation letter (CP 575)
- Your operating agreement
- Your government ID
- Sometimes a business license or proof of address

Compare a few options: a local bank or credit union (helpful if you deposit cash or want a relationship for a future loan) and online business banks (often no monthly fees and good software integrations). Look at monthly fees and how to avoid them, incoming wire and ACH fees, whether it connects to your bookkeeping software, and how many sub-accounts you can open. Make sure deposits are FDIC-insured (or NCUA-insured at a credit union); some app-based "banks" are fintech companies that hold your money at partner banks, so read how the insurance works.

#### A Simple Account Setup That Works

Many small businesses do well with this layout:

| Account | Purpose |
|---|---|
| **Operating checking** | All income lands here; all business expenses are paid from here |
| **Tax savings** (a business savings account or sub-account) | Move your tax set-aside percentage (§18) here every time you get paid; don't touch it except to pay taxes |
| **Business credit card** | Business expenses only; pay it in full monthly from operating checking |
| **Optional: profit or reserve savings** | A cushion for slow months (§23) |

Every transfer from the business to you is an **owner's draw** (for a sole proprietor or default LLC). It's not a salary and not a deduction; it's just you taking your own profit. Taxes are based on the business's profit, not on how much you draw.

#### Payment Rails

You'll also need ways to get paid. The common choices:

| Rail | Typical cost | Good for | Watch out for |
|---|---|---|---|
| **ACH bank transfer** | Low or free | Business clients paying invoices | Takes a few business days; verify bank details by phone before changing them |
| **Card processors** (Stripe, Square, PayPal and others) | A percentage plus a fixed fee per transaction; Stripe's standard US online card rate, for example, has long been 2.9% + 30¢ | Online sales, card-paying clients, subscriptions | Fees add up; chargebacks; payouts can be held for new accounts |
| **Wire transfer** | Fees on one or both ends | Large or international payments | Irreversible; the favorite tool of scammers |
| **Checks** | Free to receive | Old-school clients | Slow; mobile deposit helps |
| **App stores** | A commission on each sale (§27) | Apps | Payouts lag sales by about a month or more |

Check each provider's current pricing page; fees change and vary by country and card type.

> [!WARNING]
> **Payment-change requests are a classic fraud.** If anyone emails asking you to pay an invoice to a *new* bank account, or a "client" asks you to change where *you* send a refund, call a known phone number (not one in the email) to confirm before moving any money. The same goes for your own clients: tell them up front that your bank details will never change by email.

> **Try It Yourself (15 mins):** Compare two business checking accounts you could open: one local bank or credit union and one online bank. Note monthly fees, fee waivers, incoming ACH and wire fees, sub-accounts, bookkeeping integrations and insurance. Pick one.

### 14. Bookkeeping: Cash vs. Accrual, Chart of Accounts, Software

**Bookkeeping** is recording every dollar in and out of the business, in categories, so you can answer three questions at any moment: Am I making money? Where is it going? What do I owe in taxes?

Good books aren't about being an accountant. They're a habit: 15 minutes a week categorizing transactions beats a panicked weekend in March.

#### Cash vs. Accrual

| Method | When you record income | When you record expenses | Who uses it |
|---|---|---|---|
| **Cash** | When the money arrives | When you pay | Most small service businesses and freelancers |
| **Accrual** | When you earn it (send the invoice) | When you incur it (get the bill) | Larger businesses, many businesses with inventory, anyone who needs a truer monthly picture |

Under federal tax rules, most small businesses can use the cash method. The test is based on average annual gross receipts (\$32 million for tax years beginning in 2026), which is far above where you'll be. Cash basis is simpler and matches your bank account. Businesses with inventory have some extra rules; small ones have simplified options, but ask a CPA if you'll hold significant stock.

#### Chart of Accounts

Your **chart of accounts** is the list of categories you sort transactions into. Keep it short and match it to the lines on **Schedule C**, so tax time is a copy-paste job.

| Type | Example accounts |
|---|---|
| **Income** | Consulting income, Product sales, App proceeds, Refunds (negative) |
| **Cost of goods sold** (products only) | Materials, Packaging, Shipping to customers |
| **Expenses** | Advertising, Car and truck (or mileage), Contract labor, Insurance, Legal and professional fees, Office expense, Software and subscriptions, Supplies, Travel, Meals (business; generally 50% deductible), Utilities and phone (business share), Bank and processing fees, Education, Licenses and fees |
| **Assets** | Operating checking, Tax savings, Equipment |
| **Liabilities** | Business credit card, Sales tax payable |
| **Equity** | Owner's contributions, Owner's draws |

Notice that **sales tax collected** is a liability, not income: it's money you're holding for the state (§16). And **owner's draws** are equity, not expenses.

#### Software Options

| Approach | Typical cost | Good for |
|---|---|---|
| **A spreadsheet** | Free | Very low volume, early days; disciplined people. The Pro Enough Guide to Spreadsheets shows how to build one well. |
| **Free or low-cost apps** (some banks include basic bookkeeping) | Free to about \$20 a month | Simple service businesses |
| **Mainstream small-business accounting software** (QuickBooks Online, Xero, FreshBooks, Wave and others) | Roughly \$15 to \$100+ a month depending on tier | Invoicing, bank feeds, reports your CPA expects |
| **Plain-text accounting** (Beancount, hledger, Ledger) | Free | Engineers who want version-controlled books in Git. The Pro Enough Guide to Getting Your Money Organized walks through it. |

Whatever you pick, connect it to your business bank and card so transactions flow in automatically, and give your CPA access (or exports) at year-end.

#### The Weekly Bookkeeping Habit

1. Categorize new transactions (bank and card feeds).
2. Attach or file receipts for anything over a small amount (§15).
3. Send any invoices due; note any that are late (§22).
4. Move your tax set-aside to the tax savings account.
5. Glance at profit-to-date and cash on hand.

At month-end, **reconcile**: check that the balance in your books matches the bank statement. If it doesn't, find out why now, while you remember.

> **Try It Yourself (15 mins):** Write your own chart of accounts: no more than fifteen expense categories, named to match Schedule C lines. If you already have a business account, categorize last month's transactions with it.

### 15. Receipts and Records: What to Keep and How Long

The IRS doesn't require a particular system, but it does require that you can **prove** your income and deductions. If you're audited and can't support an expense, it can be disallowed, along with penalties and interest.

#### What to Keep

| Record | Why |
|---|---|
| Bank and card statements | Prove payments happened |
| Receipts and invoices for expenses | Show what you bought and that it was for business |
| Invoices you sent and proof of payment | Support your income |
| 1099s and payment processor reports | Match what others reported to the IRS (§20) |
| Mileage log (date, destination, business purpose, miles) | Required if you deduct vehicle use (§19) |
| Asset records (purchase date, cost, business-use percentage) | Depreciation and, later, sale |
| Formation documents, operating agreement, EIN letter, state filings | Prove the entity exists and is in good standing |
| Contracts and signed agreements | Scope, payment terms, IP ownership |
| Sales tax returns and the records behind them | State audits (§16) |
| Payroll records (if any) | Employment tax rules |

For meals and travel, write the business purpose and who was there on the receipt or in a note. A receipt without a purpose proves you bought a sandwich, not that it was a business meal.

#### How Long

The IRS generally has **three years** from the date you filed—or from the return's original due date (April 15) if you filed early (IRC § 6501(b)(1))—to audit a return. That stretches to **six years** if you substantially understate income (by more than 25%), and there's no limit for fraud or a return that was never filed. Records for property (like equipment or a building) should be kept until the period of limitations expires for the year you **dispose** of it. Employment tax records: at least four years. Many accountants suggest keeping tax returns themselves forever and supporting records for at least seven years, which covers most situations comfortably. States have their own rules, often similar or a bit longer.

#### A System That Survives an Audit

- Snap photos or forward email receipts to a single place (most bookkeeping apps can attach them to transactions).
- Use a folder structure by year: `2026/receipts`, `2026/bank`, `2026/1099s`, `2026/tax-returns`, plus a permanent `formation/` folder.
- Back it up twice (one copy off-site or in the cloud). The Pro Enough Cybersecurity Primer covers backups and account security; a business's records are worth protecting.

> **Try It Yourself (10 mins):** Create the folder structure above for the current year. Find one receipt from this month and file it with a one-line business purpose.

### 16. Sales and Use Tax: Nexus, Wayfair and Digital Goods

**Sales tax** trips up more small businesses than income tax, because it's run separately by 45 states plus thousands of local jurisdictions, each with its own rules. (Alaska, Delaware, Montana, New Hampshire and Oregon have no statewide sales tax, though some Alaska localities do.)

The basic idea: when you sell something **taxable** to a customer in a state where you have **nexus** (a sufficient connection), you must register with that state, collect its sales tax from the customer, and send it to the state on a schedule. The tax isn't your money; you're the collector. If you fail to collect it, the state can still make *you* pay it.

#### What Creates Nexus

- **Physical presence:** you live there, have an office, store inventory (including in a fulfillment warehouse), or have employees there.
- **Economic nexus:** after the Supreme Court's 2018 decision in ***South Dakota v. Wayfair***, states can require out-of-state sellers to collect tax once their sales into the state cross a threshold, even with no physical presence. Many states use \$100,000 in sales into the state per year; some also count transactions (200 was common), though a growing list of states has dropped the transaction count; a few use higher dollar thresholds (California, New York and Texas use \$500,000). Thresholds and what counts toward them differ by state.

For a small business, the practical upshot is: **you almost certainly have nexus in your home state**, and you probably won't cross other states' economic thresholds until you're selling a lot online.

#### What's Taxable

This is where it really varies.

| What you sell | Typical treatment (varies by state!) |
|---|---|
| Physical goods (tangible personal property) | Generally taxable, with exemptions (often groceries, some clothing, prescription drugs) |
| Services (consulting, development, design) | Often not taxable, but some states tax many services, and some tax specific ones |
| Digital goods (downloads, e-books, music) | Taxable in many states, not in others |
| Software and SaaS | Highly variable: some tax all software, some only "canned" software, some exempt SaaS |
| Shipping charges | Varies; often depends on how you list them |

Look up your state's rules for each thing you sell. Your state revenue department publishes guidance, and an SBDC adviser can help.

#### Marketplace Facilitators

If you sell through a large marketplace (Amazon, Etsy, eBay, the App Store, Google Play and others), every state with a sales tax now has a **marketplace facilitator** law that generally makes the marketplace collect and remit sales tax on sales it facilitates. That simplifies life a lot: for those sales, the platform handles it. You may still need to register in your home state, and sales through your *own* website are still your responsibility. Some states also want you to report marketplace sales on your return even though the platform paid the tax. Check your state.

#### Registering, Collecting and Filing

1. **Register** with your state revenue department before your first taxable sale. You'll get a sales tax permit (sometimes called a seller's permit). Registration is often free or cheap; beware services that charge large fees for the same form.
2. **Collect** the right rate: state plus any local rates for the location of the sale (often the delivery address). Most e-commerce platforms and payment tools can calculate this.
3. **File and pay** on the schedule the state assigns: monthly, quarterly or annually, depending on volume. **File even when you owe zero**; missing a "zero return" can bring penalties.
4. **Keep records** of every sale, the tax collected, and any exemption certificates.

The **Streamlined Sales Tax** project (streamlinedsalestax.org) is an agreement among about two dozen member states to simplify registration and administration; it offers a single registration for its member states and certified services that can handle the work for remote sellers.

#### Use Tax

**Use tax** is sales tax's twin: if you buy something taxable for your business from a seller who didn't charge your state's sales tax (an out-of-state online seller, for example), you may owe use tax on it directly to your state. Many states have a line on the business sales tax return for it.

> [!CAUTION]
> **Sales tax mistakes compound.** If you should have collected but didn't, the state can assess the tax plus penalties and interest, and you can't go back and bill customers for it. If you discover a mistake, many states offer **voluntary disclosure agreements** that reduce penalties if you come forward first (§37). Fix it early.

> **Try It Yourself (20 mins):** List everything you sell or plan to sell. For each item, look up whether your state taxes it (search your revenue department's site for "taxability" or the item type). Note whether you'll sell it through a marketplace (which collects for you) or directly (which means you collect).

### 17. Federal Income Tax for the Self-Employed: Schedule C, SE Tax and QBI

For a sole proprietor or single-member LLC with default treatment, the business doesn't file its own federal income tax return. Instead, you add a few schedules to your personal **Form 1040**. Here's the flow, with **Priya's** first-year numbers from Part 5 as the running example.

```mermaid
flowchart TD
    A["Gross receipts: 84,500"] --> B["minus business expenses: 13,500"]
    B --> C["Schedule C net profit: 71,000"]
    C --> D["Schedule SE: self-employment tax 10,032"]
    C --> E["Form 1040 income"]
    D --> F["Half of SE tax deducted: 5,016"]
    F --> E
    E --> G["minus standard deduction and QBI deduction"]
    G --> H["Taxable income: 39,907"]
    H --> I["Income tax: 4,541"]
    I --> J["Total federal tax: 14,573"]
    D --> J
```

*Figure 6. How a single-member LLC's profit flows through a personal tax return. Numbers are Priya's fictional 2026 figures from `code/set_aside.py`.*

#### Schedule C: Profit or Loss From Business

**Schedule C** lists your gross receipts, cost of goods sold (if any), and expenses by category, and computes **net profit**. That's the number everything else is built on. If you have more than one distinct business, each gets its own Schedule C.

#### Self-Employment Tax (Schedule SE)

As an employee, you paid 7.65% for Social Security and Medicare and your employer quietly paid another 7.65%. Self-employed, you pay both halves as **self-employment (SE) tax**:

- **12.4%** for Social Security, on net earnings up to the year's wage base (**\$184,500 for 2026**)
- **2.9%** for Medicare on all net earnings, plus an extra 0.9% Additional Medicare Tax on earnings above \$200,000 (single)
- It applies to **92.35%** of net profit (a built-in adjustment that mimics the employer's deduction), and only if net earnings are \$400 or more

For Priya: \$71,000 × 0.9235 × 15.3% ≈ **\$10,032**. You then get to deduct **half** of SE tax (\$5,016 for Priya) on your 1040 when figuring income tax.

This is the tax that surprises first-time founders most. Even if your income is low enough that you owe little or no income tax, SE tax still applies to profit.

#### The QBI Deduction

The **qualified business income (QBI) deduction** (Section 199A) lets many owners of pass-through businesses deduct up to **20%** of their qualified business income. The 2017 law created it as a temporary deduction; the 2025 tax law made it **permanent** and, starting in 2026, widened the income range where limits phase in and added a small minimum deduction (\$400 for taxpayers with at least \$1,000 of QBI from a business they actively work in).

For most small businesses below the income threshold (**\$201,750** of taxable income for single filers and **\$403,500** for joint filers in 2026), the deduction is the lesser of 20% of QBI or 20% of taxable income before the deduction. Above the threshold, limits based on wages paid and property kick in, and owners of **specified service trades or businesses** (consulting, law, health, accounting, financial services, performing arts and others) phase out of the deduction entirely as income rises. If you're near or above the threshold, this is a CPA conversation.

For Priya, below the threshold: 20% of her taxable income before QBI (\$49,884) is \$9,977, which is less than 20% of her QBI, so her deduction is **\$9,977**.

#### Putting It Together

| Line | Priya (2026, single) |
|---|---|
| Schedule C net profit | \$71,000 |
| SE tax | \$10,032 |
| Deduction for half of SE tax | −\$5,016 |
| Adjusted gross income | \$65,984 |
| Standard deduction (2026, single) | −\$16,100 |
| QBI deduction | −\$9,977 |
| Taxable income | \$39,907 |
| Income tax (2026 brackets) | \$4,541 |
| **Total federal tax** | **\$14,573** (about 20.5% of profit) |

![Stacked bar showing Priya's \$71,000 of profit split into self-employment tax of about \$10,000, federal income tax of about \$4,500, an estimated state income tax, and the remainder she keeps](figures/fig03_where_profit_goes.svg)

*Figure 7. Where Priya's first-year profit goes. State tax uses a made-up flat 4% rate for her fictional state; yours will differ.*

State income tax comes on top in most states. Some states have none; others have their own forms and rates, and a few cities add one too.

> [!NOTE]
> **Your exact numbers will differ.** This example ignores credits, retirement contributions, health insurance, other income and state rules. Tax software or a CPA will produce the real figures. The goal here is to understand the *shape*: profit, minus expenses, then SE tax on top of income tax.

> **Try It Yourself (5 mins):** Run the calculator in §18 with a profit you think is realistic for your first year. Compare SE tax and income tax. Which is bigger?

### 18. Quarterly Estimated Taxes and the Safe Harbor

The US tax system is pay-as-you-go. Employees pay through withholding every paycheck. Self-employed people pay through **estimated tax payments** during the year. If you wait until April to pay everything, you can owe an **underpayment penalty** (really an interest charge) on top of the tax.

#### Who Has to Pay

Generally, you need to make estimated payments if you expect to owe **\$1,000 or more** in federal tax for the year after subtracting withholding and credits. If you still have a W-2 job, you can sometimes cover the business's tax by increasing withholding at the job instead (file a new Form W-4), which counts as paid evenly through the year.

#### When

For calendar-year individuals, the four payment due dates are roughly:

| Payment | Covers income earned | Due (moves to the next business day on weekends and holidays) |
|---|---|---|
| 1 | January 1 – March 31 | April 15 |
| 2 | April 1 – May 31 | June 15 |
| 3 | June 1 – August 31 | September 15 |
| 4 | September 1 – December 31 | January 15 of the next year |

Notice they're not evenly spaced. June 15 comes only two months after April 15.

#### How Much: The Safe Harbor

You avoid the federal underpayment penalty if your total withholding plus timely estimated payments are at least the **smaller** of:

- **90%** of this year's tax, or
- **100%** of last year's tax (**110%** if last year's adjusted gross income was more than \$150,000, or \$75,000 if married filing separately). This option requires that last year's return covered a full 12 months.

The prior-year option is a gift to new businesses: your income is unpredictable, but last year's tax is a known number printed on last year's return. Pay a quarter of it on each due date and you're safe from the penalty, even if this year's tax turns out higher. You'll still owe the difference in April, so keep saving.

#### The Set-Aside Calculator

Here's a small, standard-library Python script (it's in the repo as `code/set_aside.py`) that estimates the federal tax on a year's profit using 2026 figures and works out the safe-harbor payment. It's a planning tool, not tax software: it assumes a single filer with only business income and the standard deduction, and it ignores state tax and credits.

```python
# From code/set_aside.py (abridged): 2026 single-filer figures
STANDARD_DEDUCTION_SINGLE = 16_100
BRACKETS_SINGLE = [(12_400, 0.10), (50_400, 0.12), (105_700, 0.22),
                   (201_775, 0.24), (256_225, 0.32), (640_600, 0.35),
                   (float("inf"), 0.37)]
SS_WAGE_BASE = 184_500

def se_tax(profit, w2_wages=0.0):
    base = max(profit, 0) * 0.9235
    if base < 400:
        return 0.0
    return min(base, max(SS_WAGE_BASE - w2_wages, 0)) * 0.124 + base * 0.029

def safe_harbor(this_year_total, prior_tax, prior_agi):
    prior = prior_tax * (1.10 if prior_agi > 150_000 else 1.00)
    return min(0.90 * this_year_total, prior)
```

Run it with Priya's numbers (\$71,000 expected profit; last year's total tax was \$11,400 on an AGI of \$96,000 from her old job):

```bash
python3 code/set_aside.py --profit 71000 --prior-tax 11400 --prior-agi 96000
```

```text
Net business profit          $    71,000
Self-employment tax          $    10,032
  deductible half of SE tax  $     5,016
Adjusted gross income        $    65,984
QBI deduction (20%)          $     9,977
Taxable income               $    39,907
Federal income tax           $     4,541
Total federal tax (est.)     $    14,573
Effective rate on profit          20.5%
Safe-harbor payments needed  $    11,400  (= $2,850 per quarter)
Suggested set-aside                 26%  of each payment received (federal + ~5% for state)
```

Read the output like this: Priya's federal tax will be around \$14,573, but to avoid the penalty she only *has* to pay \$11,400 during the year (100% of last year's tax), or \$2,850 a quarter. She'll owe the rest (about \$3,200) when she files in April. To have that money ready, she moves **26% of every payment she receives** into her tax savings account: federal tax plus a cushion for her state.

![Line chart of Priya's cumulative tax liability building through 2026 compared with her four \$2,850 safe-harbor payments, showing the gap she covers from her tax savings account when she files in April](figures/fig04_estimates_vs_liability.svg)

*Figure 8. Safe-harbor payments versus the tax actually building up during the year. The gap at the end is paid with the April return, from money already set aside.*

#### How to Pay

- **IRS Direct Pay** (free, from a bank account): choose "Estimated Tax" and Form 1040-ES.
- **Your IRS Online Account**, which shows payment history too.
- **Debit or credit card** through IRS-approved processors (they charge a fee).
- Check or money order with a Form 1040-ES voucher.

The IRS has been moving individual taxpayers off the older EFTPS system and toward Direct Pay and the Online Account, so check IRS.gov/payments for current options. Pay your **state** estimates too; most states with an income tax have a similar system and schedule.

> [!TIP]
> **Uneven income? Use the annualized method.** If most of your income arrives late in the year, the IRS's annualized income installment method (Form 2210, Schedule AI) can reduce or eliminate a penalty for small early payments. It takes more work; tax software or a CPA can handle it.

> **Try It Yourself (10 mins):** Find "total tax" on last year's Form 1040. Run `python3 code/set_aside.py --profit <your guess> --prior-tax <that number> --prior-agi <last year's AGI>`. Put the four due dates and the per-quarter amount in your calendar right now.

### 19. Deductions That Matter: Home Office, Vehicle, Equipment and Depreciation

A business can deduct expenses that are **ordinary and necessary** for its trade: common in your field and helpful for the business. Personal expenses aren't deductible, and mixed-use expenses are deductible only for the business share. Here are the big ones for small businesses.

#### Home Office

You can deduct a home office if a specific part of your home is used **regularly and exclusively** for business, and it's your principal place of business (or a place you meet clients, or a separate structure used for business). "Exclusively" matters: a desk in the corner of the guest bedroom where your family also watches TV doesn't qualify. IRS Publication 587 covers the details.

Two methods:

| Method | How it works | Pros and cons |
|---|---|---|
| **Simplified** | \$5 per square foot of office space, up to 300 square feet (max \$1,500) | Easy; no depreciation; no records of home expenses needed |
| **Regular** | Business percentage of actual home expenses (rent or mortgage interest, utilities, insurance, repairs), plus depreciation if you own | Often larger, but more records; depreciation can create tax when you sell the home |

Either way, the home office deduction generally can't create a loss on Schedule C; any excess under the regular method carries forward.

#### Vehicle

If you drive for business (to clients, suppliers, the post office; **not** your regular commute to a fixed workplace), you can deduct either:

- The **standard mileage rate**: **72.5 cents per mile for 2026**, plus business parking and tolls, or
- **Actual expenses** (gas, insurance, repairs, depreciation) times your business-use percentage.

Either way, keep a **mileage log**: date, destination, purpose, miles. Apps that track drives automatically make this painless. If you want to use the standard rate for a car you own, you generally must choose it in the first year you use the car for business.

#### Equipment, Section 179 and Depreciation

Buying a computer, camera, 3D printer or tools for the business is a deductible expense, but the timing depends on the item:

- **The de minimis safe harbor:** businesses without audited financial statements can elect to deduct items costing up to **\$2,500 per item or invoice** right away, as long as they treat them consistently in their books. This covers most laptops and small equipment.
- **Section 179 expensing:** lets you deduct the full cost of qualifying equipment in the year you put it in service instead of depreciating it over years. The limit is far above what a small business will hit (about \$2.56 million for 2026 under the 2025 tax law), but the deduction can't exceed your business's taxable income.
- **Bonus depreciation:** the 2025 tax law restored **100%** bonus depreciation, permanently, for qualifying property acquired after January 19, 2025, which has a similar effect.
- **Regular depreciation (MACRS):** spreads the cost over the asset's recovery period (for example, five years for computers). Sometimes spreading deductions makes sense, like when this year's income is low and you expect higher income later.

IRS Publication 946 is the full depreciation manual. If you deduct a big purchase now and later sell it or stop using it for business, some of that deduction can come back as income ("recapture"), so keep records.

#### Other Common Deductions

| Expense | Notes |
|---|---|
| Software, subscriptions, hosting, domains | Fully deductible if for business |
| Phone and internet | Business-use percentage only |
| Professional fees | CPA, attorney, bookkeeper |
| Insurance | Business policies (§25) |
| Education | Courses and books that maintain or improve skills for your current business |
| Business meals | Generally 50% deductible with a documented business purpose; entertainment (tickets, golf) is not deductible |
| Travel | Overnight business travel: transportation, lodging, 50% of meals |
| Startup costs | Up to \$5,000 deductible in the first year (reduced if startup costs exceed \$50,000), the rest amortized over 15 years |
| Self-employed health insurance | Deducted on Form 1040 (not Schedule C) if you're not eligible for an employer's plan |
| Retirement contributions | Deducted on Form 1040 (§21) |

> [!CAUTION]
> **A deduction saves a fraction of what it costs.** At Priya's rates, a \$1,000 deductible expense saves roughly \$250 in tax. It still costs her \$750. Buy things because the business needs them, not "for the write-off."

> **Try It Yourself (10 mins):** Measure the space you'd use as a home office. Does it pass "regular and exclusive" honestly? Compute the simplified deduction (square feet × \$5, up to 300 square feet).

### 20. 1099s Coming and Going

**Information returns** are how the IRS cross-checks income. Other people report what they paid you, and you report what you paid others. The IRS's computers match them to tax returns.

#### 1099s You Receive

- **Form 1099-NEC (Nonemployee Compensation):** a business that pays you for services generally sends one if it paid you enough in the year. For payments made in **2026**, the threshold rose from \$600 to **\$2,000** under the 2025 tax law, and it's indexed for inflation after that.
- **Form 1099-K:** payment processors and marketplaces report payments made through them. The 2025 tax law restored the threshold to **more than \$20,000 and more than 200 transactions** in a year. Some states have lower thresholds of their own.
- **Card payments go on a 1099-K, not a 1099-NEC.** Clients who pay you by card or through a payment app don't need to send a 1099-NEC for those payments, because the processor reports them.

**Report all your income whether or not you get a 1099.** The thresholds are about who has to *file a form*, not about what's taxable. Your books, not your 1099s, are the source of truth; the 1099s are a cross-check.

#### 1099s You Send

If your business pays a **contractor** (an individual, partnership or LLC that isn't taxed as a corporation) \$2,000 or more for services during 2026, you generally must:

1. Collect a **Form W-9** from them *before* you pay (it gives you their legal name, tax classification and taxpayer ID).
2. File **Form 1099-NEC** with the IRS and send a copy to the contractor by **January 31** (for 2026 payments, that falls on a Sunday, so the deadline is February 1, 2027). The IRS's free **IRIS** portal lets you e-file 1099s online.

Payments to most corporations are exempt, and payments made by card or through a payment app are reported by the processor instead. Rents, royalties, prizes and some other payments use Form 1099-MISC with their own thresholds (royalties have a much lower one).

> [!TIP]
> **Get the W-9 before the first payment.** Chasing contractors for tax IDs in January is miserable. Make "W-9 on file" part of your onboarding checklist.

> **Try It Yourself (5 mins):** Download a blank Form W-9 from IRS.gov and fill it out for your own business (don't send it anywhere). For a single-member LLC, notice where the instructions tell you to list your own name and where to put the LLC's name. That's what your clients will see.

### 21. Retirement for the Self-Employed

When you leave a job, you lose the 401(k) and the employer match. The good news: self-employed people have access to some of the most generous retirement plans there are, and contributions can reduce your taxes. (The Pro Enough Guide to Personal Finance & Wealth Building covers investing and retirement strategy; here's what's specific to the self-employed.)

#### The Main Options (2026 Limits)

| Plan | Who can contribute | 2026 limits | Good for |
|---|---|---|---|
| **Solo 401(k)** (one-participant 401(k)) | You (and a spouse working in the business), with no other employees | As "employee": up to **\$24,500** of elective deferrals (**\$8,000** more at 50+, or **\$11,250** at ages 60–63). As "employer": up to 25% of compensation (about 20% of net self-employment earnings for sole proprietors). Combined cap: **\$72,000**, not counting catch-ups | Saving the most at moderate incomes; Roth option often available |
| **SEP-IRA** | Employer contributions only; must cover eligible employees at the same percentage | About 20% of net self-employment earnings (25% of W-2 pay in an S-corp), up to **\$72,000**; compensation counted up to \$360,000 | Simplicity; can be opened and funded up to the tax filing deadline (including extensions) |
| **Traditional or Roth IRA** | Anyone with earned income (Roth has income limits) | **\$7,500** (plus a catch-up at 50+) | Everyone; in addition to the above, within limits |
| **SIMPLE IRA** | Small employers with employees | Lower limits | Businesses with a few employees |

The rough difference for a one-person business: because the Solo 401(k) adds the employee deferral on top of the employer contribution, it lets you put away much more at lower incomes. For Priya, with about \$66,000 of net earnings after the SE tax deduction, a SEP-IRA would cap out around \$13,200, while a Solo 401(k) could take that plus up to \$24,500 more in deferrals.

The catches: a Solo 401(k) must generally be **set up** by a deadline (for a sole proprietor's first year, recent law allows setting it up by the tax filing deadline for employer contributions and, in some cases, employee deferrals; rules have changed, so check), and once plan assets pass \$250,000 you'll file an annual **Form 5500-EZ**. A SEP is simpler but can get expensive if you hire, since you must contribute the same percentage for eligible employees.

> [!NOTE]
> **Limits change every year.** The numbers above are the 2026 figures the IRS announced in November 2025. Check IRS.gov's retirement plan pages for the current year before contributing.

> **Try It Yourself (10 mins):** Using your expected net profit, estimate 20% of (profit − half of SE tax) as a rough SEP or Solo 401(k) employer limit. Then add the 2026 employee deferral limit for the Solo 401(k). How different are they at your income?

---

## Part 4: Running the Business

### 22. Getting Paid: Invoicing, Terms, Processors and Collections

Revenue on paper isn't money in the bank. A remarkable number of small businesses are profitable on paper and broke in practice because they're waiting on invoices. Getting paid is a process you design, not a favor you wait for.

#### A Good Invoice

| Field | Why |
|---|---|
| Your legal business name, address and contact | Who to pay; looks professional |
| Client's legal name and billing contact | Who owes it; the right person sees it |
| Invoice number (unique, sequential) | Easy reference for both sides |
| Invoice date and **due date** | "Net 30" is ambiguous to some; write the actual date |
| Description of work, with dates or milestones, matching the contract | Prevents "what is this for?" delays |
| Quantity, rate, amount; subtotal; any sales tax shown separately | Clarity; sales tax must be visible where it applies |
| Payment instructions (ACH details, card link) | Make paying easy |
| PO number, if the client uses them | Big companies often can't pay without one |
| Late fee terms, if your contract has them | Sets expectations |

#### Payment Terms

- **Due on receipt** or **Net 15** is reasonable for small clients and individuals.
- **Net 30** is the norm for businesses; large companies may push for **Net 45, 60 or even 90**. Longer terms are effectively a loan from you to them. Price accordingly or negotiate.
- **Deposits:** for projects, ask for 25–50% up front. It filters out unserious clients and funds the early work.
- **Milestones:** split big projects into paid stages. Never let unpaid work pile up beyond what you can afford to lose.
- **Retainers:** bill monthly in advance for ongoing support.
- **Late fees:** state them in your contract (and keep them within what your state allows). Even if you rarely charge them, they nudge invoices up the pile.

#### The Invoice Lifecycle

```mermaid
stateDiagram-v2
    [*] --> Draft
    Draft --> Sent: email and payment link
    Sent --> Paid: on time
    Sent --> Overdue: due date passes
    Overdue --> Paid: reminder works
    Overdue --> Escalated: 30 or more days late
    Escalated --> Paid: final notice or payment plan
    Escalated --> Collections: demand letter or small claims
    Collections --> Paid
    Collections --> WrittenOff: not worth pursuing
    Paid --> [*]
    WrittenOff --> [*]
```

*Figure 9. Invoices move through predictable states. Your job is to move them along on a schedule, not by mood.*

#### A Collections Routine

| When | Action |
|---|---|
| A few days before due | Friendly reminder with the invoice attached |
| Due date + 1 day | "Just checking this reached the right person" |
| + 7 days | Polite but firm; ask about their payment process; call your contact |
| + 14 to 30 days | Pause further work (if your contract allows); escalate to their accounts-payable department or a senior contact |
| + 30 to 60 days | Formal **demand letter** stating the amount, the contract, and a deadline; offer a payment plan |
| Beyond that | **Small claims court** (limits vary by state, often several thousand to over ten thousand dollars), a collection agency (they keep a large share), or an attorney for large amounts |

Most late payments are disorganization, not malice. Kind persistence collects most of them. §37 has the full "client won't pay" playbook.

> [!NOTE]
> **Cash-basis bad debts aren't deductible.** If you're on the cash method (§14), an unpaid invoice was never counted as income, so writing it off doesn't create a deduction. The loss is the work you did for free. That's why deposits and milestones matter.

> **Try It Yourself (20 mins):** Make an invoice template with every field in the table above. Write the three reminder emails (before due, one day late, seven days late) now, while you're calm. Save them as templates.

### 23. Cash Flow: The Runway Spreadsheet

**Profit** is revenue minus expenses over a period. **Cash flow** is money actually entering and leaving your accounts. They diverge because of payment terms, upfront purchases, taxes and owner's draws. Businesses die from running out of cash, not from being unprofitable on paper.

#### The 13-Week (or 12-Month) Cash Forecast

Build a simple spreadsheet with a column for each week or month:

| Row | What goes in it |
|---|---|
| Starting cash | Last period's ending cash |
| + Cash in | Invoices you expect to be **paid** (on their real payment date, not the invoice date), product sales, app payouts |
| − Cash out | Software, insurance, contractors, rent, equipment |
| − Tax set-aside | Transfer to the tax savings account |
| − Owner's draw | What you pay yourself |
| = Ending cash | Carried to the next column |

Then answer: **What's the lowest point, and when?** If ending cash dips near zero in any month, you know now, not then. (The Pro Enough Guide to Spreadsheets shows how to build this kind of model with formulas that update themselves.)

![Line chart of Priya's operating cash balance month by month through 2026: it falls to about \$200 in February while her first invoice is outstanding, then climbs as payments arrive, with tax-savings transfers shown as a separate rising line](figures/fig05_runway.svg)

*Figure 10. Priya's first-year cash. The early dip is net-30 terms in action: she started work in mid-January but wasn't paid until March 3.*

#### Runway and the Personal Cushion

**Runway** is how many months you could keep going if revenue stopped. For a new one-person business, many advisers suggest having several months of personal and business expenses saved before you quit a job, more if your income will be lumpy or slow to start.

#### Cash Flow Levers

- Ask for deposits and shorter terms (§22).
- Invoice the day work is delivered, not at month's end.
- Offer annual plans for products (cash up front).
- Lease or delay big purchases until the revenue is there.
- Pay yourself a steady, modest draw and leave a buffer in the business.

> **Try It Yourself (30 mins):** Build a 12-month cash forecast for your business. Put expected client payments in the month you'll actually receive them. Find your lowest month. What would you change to keep it above one month of expenses?

### 24. Contracts: Client Agreement Essentials

A contract isn't about distrust. It's a shared memory: what you agreed to do, for how much, by when, and what happens if something goes wrong. Most client disputes come from vague scope, not bad people.

#### What Every Client Agreement Should Cover

| Clause | What it says | Why it matters |
|---|---|---|
| **Parties** | Your LLC's legal name and the client's | So the LLC, not you personally, is the party (§8) |
| **Scope of work** | Specific deliverables, what's *out* of scope, how changes are handled (change orders) | Prevents scope creep, the silent profit killer |
| **Timeline** | Milestones, dependencies on the client (access, feedback) | You can't be late if they didn't send what you needed |
| **Fees and payment** | Price or rates, deposit, invoicing schedule, due dates, late fees, expenses | Gets you paid (§22) |
| **Acceptance** | How deliverables are approved, and a deadline for objections | Avoids endless "almost done" |
| **Intellectual property** | Who owns the deliverables, when ownership transfers (usually on full payment), what you keep (your pre-existing tools, code libraries, know-how), open-source components | See below |
| **Confidentiality** | What each side keeps secret, for how long | Often replaces a separate NDA |
| **Warranties and disclaimers** | What you promise (work done in a professional manner) and don't (that software will be bug-free forever) | Limits open-ended promises |
| **Limitation of liability** | Caps your total liability (often at the fees paid) and excludes indirect damages like lost profits | One mistake shouldn't cost more than the whole project paid |
| **Indemnification** | Who covers whom for third-party claims | Read carefully; one-sided indemnities are dangerous |
| **Independent contractor status** | You control how and when the work is done | Supports correct classification (§28) |
| **Term and termination** | How either side can end it, and what's owed when they do | Pay for work done to date |
| **Dispute resolution and governing law** | Which state's law, where disputes are handled | Avoid having to fight in a distant state |
| **Signature block** | "Lantern Lab LLC, by Priya Shah, Member" | Signs as the company |

#### Intellectual Property in Client Work

By default under US copyright law, the person who creates a work owns the copyright, **even if a client paid for it**, unless there's a written agreement transferring it. "Work made for hire" applies automatically to employees' work, but for independent contractors it applies only to certain categories of work *and* only with a written agreement saying so. That's why client contracts usually include an **assignment** of IP rights on payment.

Good practice for software and creative work:

- Assign the client the **deliverables** they paid for, on full payment.
- **Keep your pre-existing materials** (libraries, templates, frameworks you reuse) and give the client a license to use them as part of the deliverable.
- Disclose **open-source** components and their licenses. Don't hand a client code under a license their business can't accept.

#### NDAs

A **non-disclosure agreement** protects confidential information shared during discussions. Mutual NDAs are common and usually harmless; read the term, the definition of "confidential," and whether it sneaks in non-compete or IP-assignment clauses. Don't let an NDA give away rights to your own ideas.

#### Templates vs. a Lawyer

Templates from reputable sources (bar associations, SBDCs, freelancer organizations, well-reviewed legal-forms sites) are a reasonable start for routine work. Have an attorney draft or review your **standard** client agreement once (a one-time cost that you reuse for years), and hire one for any big, unusual or one-sided deal: large enterprise contracts, anything with uncapped indemnities, exclusivity, equity, or IP you're betting the business on.

> [!CAUTION]
> **Big clients send their own paper.** Large companies often insist on their standard vendor agreement. It will be written for them. Read the IP, indemnity, liability, insurance and payment-terms clauses closely. It's normal to ask for changes; the worst they can say is no.

> **Try It Yourself (20 mins):** Take a contract you've signed or one you'd use. Find each clause in the table above. Which are missing? Mark the three that would hurt most if something went wrong.

### 25. Insurance: What You Need and What Your Homeowner's Policy Won't Cover

An LLC protects your personal assets from the *business's* debts. **Insurance** pays for the business's *mistakes and accidents* so the business survives them. They're complementary.

#### The Common Coverages

| Coverage | What it covers | Who usually needs it |
|---|---|---|
| **General liability (GL)** | Third-party bodily injury and property damage (a client trips in your workspace; you damage a client's office) and some advertising injury | Almost everyone, especially if you meet clients or work on-site; many clients and venues require it |
| **Professional liability / errors and omissions (E&O)** | Claims that your professional work or advice caused a financial loss (a bug, a missed deadline, a bad recommendation) | Consultants, developers, designers, anyone selling expertise; often required by enterprise clients |
| **Cyber liability** | Data breaches, ransomware, notification costs, some extortion and social-engineering losses (coverage varies widely) | Anyone holding customer data or running systems for clients |
| **Product liability** | Injuries or damage caused by a product you make or sell | Makers and sellers of physical goods |
| **Business owner's policy (BOP)** | A bundle of general liability and business property coverage, often with business-interruption coverage | Small businesses with equipment or inventory |
| **Commercial auto** | Vehicles used for business | If you drive for work beyond the occasional errand; personal auto policies may exclude business use |
| **Workers' compensation** | Employee injuries | Required in most states once you have employees (rules vary) |

#### The Home-Based Business Gap

A standard homeowner's or renter's policy usually limits or excludes **business property** and **business liability**. Your work laptop and inventory may be covered only up to a small limit, and a client injured at your home office may not be covered at all. Options include a home-business endorsement on your existing policy, a separate in-home business policy, or a BOP. Call your insurer and ask directly; don't assume.

#### Buying It

- Use an **independent insurance broker** or an online small-business insurer, and get at least two quotes.
- Read what's excluded, the deductible, and whether coverage is **claims-made** (covers claims made while the policy is active, common for E&O and cyber) or **occurrence** (covers incidents that happened while it was active).
- Match limits to what your contracts require; many enterprise clients specify minimum limits.
- Small one-person service businesses often find basic GL and E&O for somewhere in the hundreds to low thousands of dollars a year, depending on industry, coverage and location. Get quotes; prices vary a lot.

> **Try It Yourself (15 mins):** Find your homeowner's or renter's policy and search it for "business." What does it say about business property and business liability? Write down the limit, if any, and one question to ask your insurer.

### 26. Intellectual Property Basics

Your business's most valuable assets may be things you can't touch: your code, your designs, your brand, your know-how. Here's the map.

| Type | Protects | How you get it | How long |
|---|---|---|---|
| **Copyright** | Original creative works: code, text, art, music, photos, video, designs | Automatically when you create and fix the work; **registration** with the US Copyright Office adds legal benefits | Generally the author's life plus 70 years; for works made for hire, 95 years from publication or 120 from creation, whichever is shorter |
| **Trademark** | Names, logos, slogans that identify the source of goods or services | Using it in commerce (common-law rights); **federal registration** with the USPTO adds nationwide rights | As long as you keep using it and renewing it |
| **Patent** | Inventions: new, useful and non-obvious processes, machines, compositions (utility patents) and designs (design patents) | Apply to the USPTO; examined; expensive | Generally 20 years from filing for utility patents |
| **Trade secret** | Valuable information kept secret (algorithms, customer lists, recipes) | Reasonable steps to keep it secret (NDAs, access controls) | As long as it stays secret |

#### Copyright

You own the copyright in your code and creative work the moment you create it. Registering costs relatively little (the Copyright Office's online fee for a single work by a single author is \$45; the standard application is \$65), and it matters if you ever need to sue: in the US you generally must register before filing an infringement suit, and timely registration makes statutory damages and attorney's fees available.

Remember the work-for-hire rule (§24): if you hire a **contractor** to write code or design your logo, you don't own it unless your agreement assigns it to you. Always get a written assignment.

#### Trademarks

Your business name, product names and logo are potential trademarks. Before you invest in a brand, search (§9). If the brand becomes important to your revenue, federal registration (from \$350 per class at the USPTO's 2026 fees) is often worth it, and a trademark attorney can improve your odds of getting through examination. Watch out for **trademark scam letters**: official-sounding solicitations (sometimes from overseas "registries") that ask you to pay fees that have nothing to do with the USPTO. The USPTO publishes warnings about them.

#### Patents

Patents are powerful and expensive: drafting and prosecuting a utility patent with an attorney commonly runs into the thousands to tens of thousands of dollars. For many small software and product businesses, speed, brand and customer relationships protect them better than a patent would. If you think you have a patentable invention:

- Don't publicly disclose it before talking to a patent attorney. The US gives inventors a one-year grace period after their own public disclosure, but most other countries don't.
- A **provisional application** reserves a filing date for 12 months at lower cost while you test the market.
- The USPTO offers reduced fees for small and micro entities, and pro bono programs for inventors with limited income.

#### Open-Source Licensing of Your Own Work

If you publish your own code, pick a license deliberately:

| License family | Examples | Effect |
|---|---|---|
| **Permissive** | MIT, Apache 2.0, BSD | Anyone can use it, including in closed-source products; Apache 2.0 adds an explicit patent grant |
| **Copyleft** | GPL, AGPL | Derivative works must be released under the same license; AGPL extends this to software offered over a network |
| **Source-available / custom** | Various | Visible but restricted (for example, no competing commercial use); not "open source" by the usual definition |

Many businesses open-source helpful libraries under MIT or Apache 2.0 for goodwill and hiring, keep the core product closed, or use a dual license (copyleft for free use, a commercial license for companies). Whatever you choose, keep track of the licenses of code *you* use: one AGPL dependency in a closed product can be a real problem. (This guide itself is licensed CC BY-SA 4.0, a copyleft license for creative works.)

> **Try It Yourself (10 mins):** Inventory your business's IP: list your names, logos, codebases, content and anything secret. Next to each, write the protection it has today (copyright automatically, trademark use, registration, NDA) and whether anyone else (a contractor, a former employer) could claim it.

### 27. Selling Software and Apps

Engineers starting businesses often sell software: mobile apps, desktop tools, SaaS subscriptions, plugins. Here's what's specific to that world.

#### App Store Accounts as an Organization

You can enroll in Apple's or Google's developer programs as an **individual** or as an **organization**. As an individual, your personal legal name appears as the seller on the store. As an organization, your LLC's name appears, and the account belongs to the business.

| Store | Organization enrollment needs | Fee |
|---|---|---|
| **Apple Developer Program** | A legal entity (LLC, corporation, etc.; DBAs and trade names aren't accepted), a **D-U-N-S Number** registered to that entity, a website on a domain associated with the organization, and authority to bind the entity | \$99 a year (fee waivers exist for some nonprofits, schools and government entities) |
| **Google Play Console** | An organization account, generally with a D-U-N-S Number, plus identity and contact verification | A one-time \$25 registration fee |

A **D-U-N-S Number** is a nine-digit business identifier from Dun & Bradstreet. Requesting one for Apple's program is free through Apple's lookup tool; it can take several business days to arrive, plus a couple more for Apple to see it. Make sure your LLC's legal name and address match *exactly* across your state filing, your D-U-N-S record and your enrollment; mismatches are the most common cause of delays. Paid "expedited" D-U-N-S services exist, but they're optional.

#### Store Commissions and Payouts

- Apple's **App Store Small Business Program** charges a reduced **15%** commission for developers who earned up to \$1 million in proceeds in the prior year (the standard rate is 30%). You have to **apply** to join it.
- **Google Play** now splits its fee in the US, UK, EEA, Australia and Japan: **10%** on the first \$1 million you earn each year and on subscriptions, **plus 5%** if you use Google's own billing. Elsewhere it charges 15% on both. The first-\$1 million rate has required enrolling, so check that step in Google's help pages. Either way, plan on about 15% while you're small. Google plans to bring the new structure to more countries through 2027.
- Payouts typically arrive about a month or more after the end of the sales period, so plan cash flow (§23).
- Stores handle sales tax or VAT collection in many countries, including US states with marketplace facilitator laws (§16), and provide reports you'll use for your books. You'll need to fill in tax forms (a W-9 for a US entity) and banking details in each store's console.

Store policies and rates change, and there have been regulatory and court-driven changes in some regions (for example, rules about linking to outside payment options). Check each store's current developer agreement and fee page.

#### Selling Directly

Selling software from your own website (licenses, subscriptions, downloads) means you handle payments (a processor; §13), refunds, sales tax on digital goods and SaaS in states where it applies (§16), and possibly VAT and GST abroad. A **merchant of record** service (several exist for software sellers) acts as the legal seller and handles global sales tax and VAT for a higher fee. Many solo founders find that worth it once they sell internationally.

#### Privacy Policies and Terms of Service

- **Privacy policy:** both major app stores require a privacy policy link for apps, and Apple requires "privacy nutrition labels" describing data collection while Google requires a Data safety form. Your website needs one too if it collects personal data (analytics, email sign-ups, payments). Write what you **actually** collect, why, who you share it with (analytics, crash reporting, payment processors), how long you keep it, and how users can ask for deletion. Several US states have comprehensive privacy laws (mostly with size thresholds), and selling to people in the EU or UK brings GDPR rules. Collecting data from children under 13 triggers COPPA; avoid it unless you know the rules.
- **Terms of service / EULA:** your rules for using the product: license grant, acceptable use, payment and refunds, disclaimers and limitation of liability, termination. Apple provides a standard EULA you can use for App Store apps.
- **Generators** can produce a starting draft. Edit it to match reality; a privacy policy that misdescribes your data practices can itself be a problem with regulators like the FTC.

#### Export Rules, in One Line

US export control rules (the Export Administration Regulations) apply to software, especially software with **encryption**; most consumer apps using standard encryption (like HTTPS) fall under exemptions, and app stores ask you an export-compliance question when you submit, so answer it carefully and read the store's guidance if you implement your own cryptography.

#### Software Business Hygiene

- Keep your code in Git, under an account owned by the business or under your control with good security (the Pro Enough Guide to Git & GitHub covers this).
- Protect the accounts that are the business: app store, domain registrar, payment processor, email. Use unique passwords and phishing-resistant two-factor authentication (the Pro Enough Cybersecurity Primer explains why and how).
- Track third-party licenses in your dependencies.

> **Try It Yourself (15 mins):** Use Apple's D-U-N-S lookup (from the Apple Developer site's enrollment help) to see whether a well-known small business near you has a D-U-N-S Number listed. Then write down your LLC's exact legal name and address exactly as they appear on your state filing, ready for when you enroll.

### 28. Hiring Help: Contractor vs. Employee, and Payroll

Eventually you'll need help: a designer for the logo, a developer for a sprint, an assistant for the inbox. The first decision is whether that person is an **independent contractor** or an **employee**, and it isn't up to you or the contract alone.

#### Classification

The IRS, the Department of Labor and your state each have their own tests, but they ask similar questions: **who controls the work?**

| Points toward employee | Points toward contractor |
|---|---|
| You set hours, methods and location | They decide how, when and where to do the work |
| You provide tools and equipment | They use their own |
| Ongoing, open-ended relationship | Defined project with an end |
| Paid by the hour or salary, no chance of profit or loss | Paid by project; can profit or lose based on their own decisions and investment |
| Work is core to what your business does, done the same way as an employee would | Has their own business: other clients, marketing, a business entity |
| Trained by you to do it your way | Brings their own skills and expertise |

- The **IRS** looks at behavioral control, financial control, and the relationship of the parties. If you're unsure, Form SS-8 lets you ask the IRS for a determination (it's slow).
- The **Department of Labor** (for minimum wage and overtime under the Fair Labor Standards Act) applies an "economic reality" test. In November 2026 the DOL finalized a rule replacing its 2024 test with one that gives the most weight to two core factors, **control** and the worker's **opportunity for profit or loss**, effective in early 2027. Courts aren't bound by it, and it doesn't change IRS rules.
- **States** often have stricter tests. Some use an "ABC test" for certain purposes, under which a worker is presumed to be an employee unless the business proves all three conditions, including that the work is outside the usual course of the business. California is the best-known example.

Misclassifying an employee as a contractor can mean back payroll taxes, penalties, back wages and overtime. When in doubt, ask a CPA or an employment attorney in your state.

```mermaid
flowchart TD
    A["I need help with work"] --> B{"Do I control how, when and where it's done?"}
    B -- "Yes" --> E["Likely an employee: set up payroll"]
    B -- "No" --> C{"Do they run their own business with other clients and their own tools?"}
    C -- "No" --> E
    C -- "Yes" --> D{"Does my state use a stricter test, like an ABC test?"}
    D -- "Yes, and the work is my core business" --> E
    D -- "No, or the work is outside my core business" --> F["Likely a contractor: W-9, contract, 1099-NEC"]
```

*Figure 11. A rough first pass at classification. Real answers depend on all the facts and on your state.*

#### Working With Contractors

- A written contract with scope, payment, IP assignment (§24) and confidentiality
- A **W-9** before the first payment, and a **1099-NEC** if you pay them \$2,000 or more in 2026 (§20)
- Let them work their way; manage outcomes, not hours

#### Your First Employee

Hiring an employee brings a checklist:

1. Register as an employer with your state (withholding and **unemployment insurance**).
2. Have the employee complete **Form W-4** (federal withholding) and **Form I-9** (employment eligibility); some states require E-Verify for some employers.
3. Report the new hire to your state's new-hire registry.
4. Get **workers' compensation** insurance as your state requires.
5. Withhold income tax and the employee's share of Social Security and Medicare, pay the employer's share, and deposit them on schedule. File quarterly **Form 941** (or annual Form 944 if the IRS tells you to), annual **Form 940** for federal unemployment tax (FUTA), and **W-2s** by January 31.
6. Follow federal and state wage, overtime, paid leave and posting requirements.

A **payroll service** (many exist, from standalone payroll apps to features in accounting software) handles calculations, deposits, filings and W-2s for a monthly fee, and is almost always worth it. Payroll tax mistakes carry steep penalties, and withheld taxes are money you hold in trust: never "borrow" them.

> **Try It Yourself (10 mins):** Think of one task you'd like to hand off. Walk it through Figure 11. Then write the three-sentence scope you'd put in a contract: deliverable, deadline, price.

---

## Part 5: Priya Builds Lantern Lab LLC

Time to put it all together. This part follows **Priya Shah**, a fictional backend engineer, through her first year in business. Everything about her, her clients and her state is made up. Federal rules and 2026 figures are real; her state, **Westland**, is fictional, so its fees and rates are invented to show the *kinds* of things states do. Wherever Westland appears, read "your state" and look up the real rules.

Here's Priya's year at a glance:

```mermaid
flowchart LR
    A["Nov-Dec 2025: validate and save runway"] --> B["Jan: form LLC, EIN, bank, insurance"]
    B --> C["Jan-Feb: first client, first invoice, D-U-N-S"]
    C --> D["Mar: first payment arrives"]
    D --> E["Apr: Q1 estimates, app launches"]
    E --> F["May: web Pro plan, sales tax collected"]
    F --> G["Jun-Sep: estimates, fixed-price project"]
    G --> H["Dec: year-end books, W-9s, 1099 prep"]
    H --> I["Jan-Apr 2027: 1099s, annual report, tax return"]
```

*Figure 12. Priya's first year, from idea to first tax return.*

### 29. From Idea to Decision

**The situation (November 2025).** Priya has spent five years building data pipelines for a logistics company. On the side she built **Shiftnote**, a small iOS app that lets maintenance crews hand off notes between shifts: what broke, what's half-fixed, what to watch. A dozen people at two local facilities use it for free. Two of their managers asked whether they could pay for a web dashboard. Separately, former colleagues keep asking her to help their small logistics companies clean up their data pipelines.

She has two business ideas tangled together: a **product** (the app and a paid web plan) and **consulting** (pipeline work). She decides to test both before quitting.

**Validation (§3).** Over three weeks Priya does fourteen short interviews with facilities managers and crew leads. She asks about the last shift handoff that went wrong and what they use today (whiteboards, group texts, a shared spreadsheet). Patterns: handoffs fail at night, managers want a history they can search, nobody wants another login. She builds a landing page describing a "Shiftnote Pro" web dashboard at \$40 per team per year and collects 31 waitlist sign-ups. For consulting, she asks two former colleagues whether they'd actually hire her; both say yes, and one, **Marlow Logistics** (fictional), sends a short letter of intent for about 30 hours a month.

**Pricing (§4).** She runs the numbers: she wants about \$85,000 a year in pay, expects about \$14,000 in business costs and \$12,000 in benefits she'll fund herself, and plans conservatively on 900 billable hours in year one, since she'll also spend time on the app.

$$
\frac{85{,}000 + 14{,}000 + 12{,}000}{900} \approx 123 \text{ dollars per hour}
$$

She rounds to **\$125 an hour**, plus fixed-price packages for well-defined projects.

**The decision.** She has seven months of personal expenses saved, a committed first client, a product with a waitlist, and health insurance lined up through the marketplace. She gives notice at her job for the end of December 2025 and writes down her six-month test from §1: "By June 30, at least \$4,000 a month in consulting and 50 paying Pro teams." (She'll check it in §38.)

**Structure (§6).** Consulting carries professional risk (a bad pipeline change could cost a client money), the App Store wants an organization account, and she wants clean separation. She chooses a **single-member LLC with default tax treatment**. She asks a SCORE mentor about the S-corp election; the mentor suggests waiting a year until she has real profit numbers (§7).

> **Try It Yourself (10 mins):** Write your own version of Priya's six-month test: one revenue number and one customer number, with a date. Put it somewhere you'll see it.

### 30. Formation Week

**Monday, January 5, 2026: the name (§9).** Priya wants the company name to be broader than the app, so she can sell other products later. She picks **Lantern Lab**. Her checks:

| Check | Result |
|---|---|
| Westland Secretary of State entity search | No "Lantern Lab" entities; one "Lanternlight Studios" (different enough) |
| USPTO trademark search (software, consulting classes) | No live marks for "Lantern Lab" in her classes |
| Web, app stores | A bakery and a podcast use similar names, in unrelated fields |
| Domain | Registers `lanternlab.example` (a stand-in for the real domain) |
| Handles | Grabs matching handles on two platforms she'll actually use |

She'll sell the app as "Shiftnote" under Lantern Lab LLC. Westland requires an assumed-name registration only if the business *transacts* under another name; she'll invoice and sign as Lantern Lab LLC, so she notes "Shiftnote = product name, no DBA needed for now" and moves on.

**Tuesday: filing (§10).** On Westland's business portal she files articles of organization:

- Name: Lantern Lab LLC
- Management: member-managed
- Registered agent: a commercial registered-agent service (\$125 a year), so her home address isn't the one in the public record for service of process
- Principal office: her home address (Westland requires one; she checks what will be public)
- Filing fee: \$100 (fictional Westland fee)

**Thursday: approval.** The state approves the filing in two days and emails a stamped PDF. She saves it to `formation/2026-01-08-articles.pdf`.

**Thursday afternoon: the operating agreement (§11).** She adapts a single-member template from her local SBDC: 100% ownership, member-managed, initial capital contribution of \$6,000, distributions when the business can afford them, and a **designee clause** naming her brother Sam as the person who can manage or wind down the business if she's incapacitated. She signs it and saves it as `formation/operating-agreement.pdf`.

**Friday: EIN (§12).** On IRS.gov (she types the address herself rather than clicking a search ad), she completes the online EIN application: limited liability company, one member, started a new business, services and software. She gets the number on screen and downloads the CP 575 letter. Total cost: \$0.

**Friday: BOI.** She checks FinCEN's BOI page. Under the current rule, domestic companies are exempt; nothing to file. She notes the date she checked.

> [!TIP]
> **Make a "formation" folder on day one.** Priya's has six files by Friday: articles, operating agreement, CP 575, registered-agent receipt, state filing receipt, and a text file listing her logins for each government portal (kept in her password manager, not the text file). Banks, app stores and her CPA will ask for these all year.

> **Try It Yourself (15 mins):** Write your own "formation week" plan in five lines: which day you'll do the name search, filing, operating agreement, EIN and bank account, and what each needs from the step before.

### 31. Bank, Books and Registrations

**Monday, January 12: the bank (§13).** Priya opens business checking and a tax savings sub-account at a local credit union that integrates with her bookkeeping app, bringing her articles, operating agreement, CP 575 and ID. She transfers her \$6,000 **capital contribution** from personal savings and records it as owner's equity. She applies for a business credit card for software and travel.

**The books (§14).** She picks a mainstream small-business accounting app on its lowest tier, connects the checking account and card, and trims the default chart of accounts to match Schedule C. She chooses the **cash method**. Every Friday at 4 p.m. she blocks 20 minutes: categorize, attach receipts, check invoices, move the tax set-aside.

**Insurance (§25).** A broker gets her quotes; she buys a bundled general liability and professional liability (E&O) policy for \$1,350 a year, after checking that the E&O limit meets what Marlow's vendor agreement requires. Her renter's policy covers business property only to a small limit, so she adds a cheap endorsement for her equipment.

**State taxes (§16).** Her consulting is a service Westland doesn't tax. App Store sales are handled by Apple as a marketplace facilitator. But the Shiftnote Pro web plan is **SaaS**, which Westland taxes at a (fictional) 6%. She'll sell it directly through a card processor, so she must collect the tax herself. She registers for a Westland sales tax permit online (free); the state assigns her **quarterly** filing. She also registers for Westland's individual estimated income tax payments (Westland has a fictional flat 4% income tax).

**Local license.** Her city, Riverton (fictional), requires a home-occupation permit for home-based businesses that don't have customer traffic: a one-page form and \$35 a year. She files it and adds the renewal date to her calendar.

**Not needed (yet):** state withholding and unemployment registrations (no employees), a DBA (she transacts as Lantern Lab LLC), and federal licenses (her business isn't regulated).

| Registration | Agency | Cost | Recurring |
|---|---|---|---|
| LLC formation | Westland Secretary of State | \$100 | Annual report, \$50, every January (fictional) |
| Registered agent | Commercial service | \$125/yr | Yearly renewal |
| EIN | IRS | Free | None |
| Sales tax permit | Westland Department of Revenue | Free | Quarterly returns, even if zero |
| Estimated income tax | IRS and Westland | Free | Four payments a year each |
| Home-occupation permit | City of Riverton | \$35/yr | Yearly renewal |
| Business insurance | Private insurer | \$1,350/yr | Yearly renewal |

> **Try It Yourself (20 mins):** Make your own version of the table above for your state and city. Leave the cost column blank where you don't know yet, and find each number on the official site.

### 32. First Client, First Invoice

**The contract (§24).** Marlow sends its standard vendor agreement. Priya reads it with the §24 checklist and finds three problems:

1. **Payment terms of Net 60.** She asks for Net 30; they agree to Net 30 for her monthly retainer invoices.
2. **IP assignment of "all work product, including pre-existing materials."** She asks them to carve out her pre-existing tools and libraries, with a license to Marlow to use them in the deliverables. They agree.
3. **Uncapped indemnity.** She asks for a limit of liability equal to fees paid in the prior 12 months. Marlow's lawyer counters with twice the fees; she accepts and checks that her E&O limit covers it.

She also asks a local attorney to review her own **standard consulting agreement** for future clients: a one-time \$750 that she'll reuse all year.

**Signing.** She signs as "Lantern Lab LLC, by Priya Shah, Member" and sends Marlow a completed **Form W-9** with the LLC's name and EIN.

**The work and the first invoice (§22).** She starts January 12 and works 24 hours in January. On January 31 she sends invoice **LL-2026-001**:

| Field | Value |
|---|---|
| From | Lantern Lab LLC, address, billing email |
| To | Marlow Logistics, Accounts Payable; PO number from her contact |
| Invoice date | January 31, 2026 |
| Due date | March 2, 2026 (Net 30) |
| Description | Data pipeline consulting, January 12–30, 2026, per SOW #1 |
| Amount | 24 hours × \$125 = \$3,000 |
| Payment | ACH details; "Our bank details will never change by email" |

From February on she bills a monthly retainer of 30 hours (\$3,750) in advance on the first of each month.

**The wait.** March 2 comes and goes. On March 3 she sends her prepared "just checking" email and calls her contact, who discovers the invoice is stuck because it went to the wrong approver. It's paid that afternoon by ACH, together with the February retainer. Priya moves **26%** of the \$6,750 (about \$1,755) into tax savings the same day, and makes a note to send invoices directly to accounts payable with the PO number in the subject line from now on.

**The cash lesson (§23).** Priya worked from January 12 but didn't see a dollar of revenue until March 3. Her operating account, after January's startup costs (laptop, insurance, legal review, fees) and February's software and design bills, got uncomfortably close to zero in February (Figure 10). Her personal runway carried her, as planned, but she adds a rule: deposits on every fixed-price project.

> [!NOTE]
> **She hired a contractor too.** In February and March Priya paid **Jordan Lee**, a freelance designer (fictional), \$2,400 by ACH for the app icon and website. She collected Jordan's W-9 before the first payment and noted in her books that she'll owe Jordan a **1099-NEC** in January, since the total is at least \$2,000 and she didn't pay by card.

> **Try It Yourself (15 mins):** Write the invoice you'd send for your first piece of work using Priya's table as a model. Then write down the date you'll send your first reminder.

### 33. The First Quarter's Estimated Tax

**Late March: the estimate (§18).** Priya opens her books. Q1 (cash basis): \$6,750 in revenue and about \$7,900 in expenses so far, so a small loss. Tempting conclusion: "I don't owe anything for Q1." But estimated tax isn't about the quarter's profit if she uses the **prior-year safe harbor**. Her 2025 Form 1040 shows **total tax of \$11,400** on an AGI of \$96,000 (below \$150,000, so 100% applies). She also runs the calculator with her expected full-year profit:

```bash
python3 code/set_aside.py --profit 71000 --prior-tax 11400 --prior-agi 96000
```

The output (shown in full in §18) estimates \$14,573 of federal tax for the year and a safe-harbor requirement of **\$11,400, or \$2,850 a quarter.** Her decision:

- Pay **\$2,850** federal on each due date (April 15, June 15, September 15 and January 15, 2027), from the tax savings account.
- Pay Westland's estimate (about \$700 a quarter at her expected income, fictional) on the same schedule.
- Keep moving **26%** of every receipt into tax savings, so the April 2027 balance due (about \$3,200 federal, plus state) is already there.

**April 15: paying.** She pays on IRS Direct Pay (reason: Estimated Tax, Form 1040-ES, tax year 2026), saves the confirmation number in `2026/taxes/`, and pays Westland on its portal. Her tax savings account didn't have the full \$3,550 yet (it held about \$1,755 from March's single payment), so she tops it up from operating cash. Lesson learned: the first payment arrives before the money does. She makes the transfer automatic going forward.

**April 30: the zero sales tax return.** Shiftnote Pro hasn't launched, so she had no taxable sales in Q1. She files Westland's quarterly sales tax return anyway, reporting \$0. Skipping it would have triggered a late-filing notice and a penalty, even with nothing owed.

![A twelve-month calendar grid for Priya's 2026 and early 2027 showing estimated tax dates, quarterly sales tax returns, the January annual report, 1099 deadlines, insurance and permit renewals, and the April tax return](figures/fig06_compliance_calendar.svg)

*Figure 13. Priya's compliance calendar. Federal dates are real; Westland and Riverton dates are fictional examples of the kinds of deadlines states and cities set.*

> **Try It Yourself (10 mins):** Put your own four federal estimated-tax dates for the coming year into your calendar with a reminder a week before each. Add your state's dates if it has an income tax.

### 34. Going Live on the App Store as an Organization

**January 20: D-U-N-S (§27).** Priya uses the D-U-N-S lookup on Apple's developer site. Lantern Lab LLC isn't listed (it's two weeks old), so she submits a free request with the LLC's legal name and address exactly as they appear on her articles. The number arrives by email eight business days later.

**February: enrollment.** She enrolls in the Apple Developer Program as an organization: legal entity name, D-U-N-S Number, her website on `lanternlab.example`, and confirmation that she has authority to bind the company (she's the sole member). Enrollment stalls for a few days because she typed "Lantern Lab, LLC" (with a comma) in one place; Apple's records match the D-U-N-S entry exactly. She contacts support, fixes it, and pays the \$99 annual fee with the business card. She then applies to the **App Store Small Business Program** for the 15% commission rate.

**March: the store paperwork.** In App Store Connect she completes the tax form (a W-9 for Lantern Lab LLC), adds the business bank account for payouts, and signs the paid-apps agreement. She writes a privacy policy that matches reality: Shiftnote stores crew notes in the customer's own account, uses a crash-reporting service, and has no ads or tracking. Her privacy label says the same. On export compliance, the app uses only standard HTTPS encryption, so she answers accordingly after reading Apple's guidance.

**April 20: launch.** Shiftnote 2.0 launches with a free tier and an in-app subscription. Because Apple collects from customers and pays her proceeds net of its commission, she records App Store **proceeds** (after Apple's 15%) as income when payouts arrive, starting in June.

**May: Shiftnote Pro on the web.** She launches the web dashboard with card payments through a processor, set up to charge Westland's 6% tax on Westland customers. Of her first 20 sign-ups (from the waitlist), 6 are in Westland. Out-of-state sales are a tiny fraction of any state's economic nexus threshold, so she collects only Westland's tax, records it in **sales tax payable**, and checks her totals each quarter against the thresholds in the states where she has the most customers.

**Year totals (cash received in 2026):**

| Income stream | 2026 receipts | Notes |
|---|---|---|
| Consulting | \$72,500 | Marlow \$40,500, Bright Basin Co-op project \$18,000, four small projects \$14,000 |
| App Store proceeds | \$8,400 | After Apple's 15%; Apple handles sales tax |
| Shiftnote Pro (web) | \$3,600 | 90 team plans at \$40; 36 went to Westland customers, so she also collected and remitted about \$86 of Westland sales tax (not income) |
| **Gross receipts** | **\$84,500** | |

> **Try It Yourself (10 mins):** If you sell (or will sell) software, write down every place it'll be sold and who is responsible for sales tax in each: you, the store, or a merchant of record.

### 35. Year-End and the First Filing Season

**December 2026: closing the books.** Priya reconciles every account through December 31, files the last receipts, and prints a profit-and-loss report. Her expenses for the year:

| Expense | Amount | Notes |
|---|---|---|
| Software and subscriptions (incl. hosting, domain) | \$1,950 | |
| Apple Developer Program | \$99 | |
| Laptop | \$2,400 | Deducted under the de minimis safe harbor (§19) |
| Contract labor (Jordan Lee, design) | \$2,400 | 1099-NEC required |
| Insurance (GL + E&O) | \$1,350 | |
| Home office (simplified: 200 sq ft × \$5) | \$1,000 | §19 |
| Vehicle (1,200 business miles × \$0.725) | \$870 | Mileage log kept in an app |
| CPA planning session | \$1,200 | Mid-year; also reviewed her books |
| Legal (contract review) | \$750 | |
| Phone and internet (business share) | \$720 | 40% of the bills |
| Books and courses | \$370 | |
| State fees, registered agent, and city permit | \$260 | \$100 LLC + \$125 agent + \$35 permit (§31) |
| Payment processing fees | \$131 | On web sales |
| **Total** | **\$13,500** | |

**Net profit: \$84,500 − \$13,500 = \$71,000**, right where she projected.

**The S-corp check-in.** At her mid-year CPA session she asked about the S-corp election. With about \$71,000 of profit and a reasonable salary for her role well above half of that, the CPA showed her that payroll costs and the extra return would eat most of the savings this year (Figure 3 shows the same shape). They agreed to revisit it once profit is steady at a higher level.

**January 2027: the paper storm.**

| Date (2027) | Task | Done by |
|---|---|---|
| Jan 15 | Q4 federal estimated tax (\$2,850) and Westland estimate | Direct Pay; Westland portal |
| Jan 15 | Renew registered agent and Riverton permit | Online |
| By Jan 31 | Westland annual report (\$50, fictional) in the LLC's anniversary month | Westland portal |
| Feb 1 (Jan 31 is a Sunday) | File **1099-NEC** for Jordan (\$2,400) with the IRS and send Jordan a copy | IRS IRIS portal |
| Late Jan–Feb | Receive 1099-NECs from Marlow (\$40,500) and Bright Basin (\$18,000) | Check them against her books |
| Jan 31 (fictional) | Westland Q4 sales tax return | Westland portal |

Her other four consulting clients paid by card through her processor, so they didn't send 1099-NECs, and her processor volume was far below the 1099-K threshold, so she gets no 1099-K either. She reports **all** \$84,500 anyway, because her books, not the forms, are what she reports.

A letter arrives from the "Westland Corporate Records Service" (fictional) offering to file her "annual minutes compliance statement" for \$185, with a payment slip that looks like a government bill. Her state doesn't require annual minutes for LLCs, and the official annual report costs \$50 on the state's own website. She shreds it and reports it to the state attorney general's consumer protection office (§37).

**April 15, 2027: the return.** Her CPA prepares her 2026 Form 1040 with **Schedule C** (\$71,000 profit), **Schedule SE** (\$10,032 SE tax), the QBI deduction (Form 8995), and the Westland return. The federal result is close to the calculator's \$14,573 total. She paid \$11,400 in estimates, so she owes about \$3,200 with the return, and because she met the prior-year safe harbor, there's **no underpayment penalty**. The money is already waiting in tax savings.

**Retirement.** Before filing, she considers a SEP-IRA contribution for 2026 (allowed up to the filing deadline). She decides instead to open a **Solo 401(k)** for 2027, so she can make employee deferrals from her monthly draws and save more at her income (§21).

**What she'd tell her past self:** "Set up the tax transfer before the first invoice. Send invoices to accounts payable, not just your contact. File the zero returns. Get deposits."

> **Try It Yourself (15 mins):** Make a one-page list of everything Priya did in January–April 2027. Mark which items would apply to you, and which would differ in your state.

---

## Part 6: Keeping It Healthy

### 36. The Compliance Calendar and Good Standing

Most small-business trouble isn't dramatic. It's a missed date: an annual report that didn't get filed, a sales tax return skipped because nothing was owed, a license that quietly expired. The fix is boring and completely effective: **a compliance calendar** you set up once and trust.

#### What Goes on It

| When | Federal | State (typical; check yours) | Local and private |
|---|---|---|---|
| **Monthly** | Payroll tax deposits (if you have employees; the schedule depends on size) | Sales tax returns for higher-volume sellers | Bookkeeping close and bank reconciliation |
| **Quarterly** | Estimated tax: Apr 15, Jun 15, Sep 15, Jan 15. Form 941 (if employees) | Sales tax returns (most small sellers); state estimated tax; state payroll and unemployment returns (if employees) | Review cash forecast |
| **January** | 1099-NEC and W-2 deadline (Jan 31); Q4 estimate (Jan 15) | Many states' annual sales tax returns and some annual reports | Renew annual subscriptions, permits |
| **March 15** | Partnership (1065) and S-corp (1120-S) returns for calendar-year entities; S-corp election deadline for the current year | | |
| **April 15** | Form 1040 with Schedule C and SE (or an extension, which extends the time to *file*, not to *pay*); Q1 estimate | Most state income tax returns | |
| **Varies by state** | | **Annual report or franchise tax** (an anniversary month, a fixed date, or with the tax return); registered agent renewal | Business license and permit renewals; insurance renewal |
| **As things change** | Update the IRS on address or responsible-party changes (Form 8822-B) | Update the state on address, agent or member changes | Update licenses |

#### Good Standing

Your LLC is in **good standing** when it's current on state filings and fees. Fall behind and the state can mark it delinquent, then **administratively dissolve** (or revoke) it, often after notices you might not see if they went to an old address or your registered agent. Consequences can include losing the exclusive right to your name, being unable to sue in the state's courts, trouble with banks and platforms that check status, and, in the worst case, weakening your liability protection (§8). Most states let you **reinstate** by filing the missing reports and paying back fees and penalties; §37 covers it.

#### Make It Automatic

- Put every date in a shared calendar with a reminder **two weeks before** and another **two days before**.
- Turn on email reminders from your state's business portal, your revenue department and your registered agent, if they offer them.
- Keep a one-page **compliance list** (Appendix A has one) with each obligation, its agency, its website, its due date, the last date you filed, and where the confirmation is saved.
- Review it every January, when you're doing year-end anyway.

> [!TIP]
> **Use your state's official reminders, not the mailers.** Official reminders come from the state's own domain or your registered agent. The official-looking letters with high fees that arrive by mail usually come from private companies (§37).

> **Try It Yourself (20 mins):** Fill in the compliance calendar in Appendix A for your business with real dates and real links. Then put every date in your calendar app with two reminders each.

### 37. The Business Hit a Snag, Now What?

Every business hits snags. Most are fixable, especially if you deal with them early and in writing. Here's a playbook for the common ones.

```mermaid
flowchart TD
    A["Something went wrong"] --> B{"Is there a deadline in a letter or notice?"}
    B -- "Yes" --> C["Write the deadline down today; verify the sender independently"]
    B -- "No" --> D["Write down what happened, with dates and documents"]
    C --> E{"Is it from a real agency?"}
    E -- "No, it's a solicitation or scam" --> F["Don't pay; report it; check status on the official site"]
    E -- "Yes" --> G{"Do you understand it and agree?"}
    G -- "Yes" --> H["Respond or pay by the deadline; keep proof"]
    G -- "No" --> I["Call a CPA, EA or attorney before the deadline"]
    D --> J["Use the matching playbook below"]
```

*Figure 14. First moves when something goes wrong: find the deadline, verify the sender, write it down.*

#### A Client Won't Pay

1. **Check yourself first.** Did the invoice reach the right person, with the PO number and correct details? Did you deliver what the contract says? Is there a dispute about the work?
2. **Follow the routine in §22**: reminders, a phone call, escalation to accounts payable.
3. **Pause work** if your contract allows. Don't keep building up unpaid work.
4. **Offer a payment plan** in writing if they're struggling but honest.
5. **Send a demand letter**: the amount, the contract clause, a final deadline, and what you'll do next. Many invoices get paid at this step.
6. **Small claims court** for amounts under your state's limit: inexpensive filing fees, no lawyer needed. For larger amounts, an attorney's demand letter or a collection agency.
7. **Decide when to stop.** If collecting would cost more than the debt, write it off, learn the lesson (deposits!), and move on.

#### An IRS or State Notice Arrives

- **Don't ignore it, and don't panic.** Most notices are routine: a math correction, a missing form, a mismatch between a 1099 and your return.
- **Verify it's real.** The IRS usually initiates contact by **mail**, not by surprise phone call, text or social media, and never demands payment by gift card, wire or crypto. Check the notice number on IRS.gov ("Understanding your IRS notice or letter"), and call the number listed on IRS.gov, not one in a suspicious letter. For state notices, log in to the state's portal directly.
- **Read the deadline**; some notices give 30 days to respond before options narrow.
- **Compare it with your records.** If the notice is right, pay or set up a payment plan (the IRS offers online payment plans). If it's wrong, respond in writing with documents.
- **Get help** from a CPA or enrolled agent for anything you don't understand, any audit letter, or any large amount. The **Taxpayer Advocate Service** (an independent organization within the IRS) helps when a problem is causing hardship or isn't being resolved through normal channels.

#### You Missed the Annual Report and Lost Good Standing

1. Look up your LLC on the Secretary of State's site to see its status.
2. If it's delinquent, file the overdue report(s) and pay fees and penalties on the official site right away.
3. If it was **administratively dissolved**, look for your state's **reinstatement** process; many states allow it within a period of years, with back fees. Act quickly, because someone else may be able to register your name after dissolution.
4. Check whether your registered agent address is current, since that's usually where the warnings went.
5. Tell your bank and any platforms if they flagged the status, and save the reinstatement certificate.
6. Fix the root cause: calendar reminders (§36).

#### You Made a Sales Tax Mistake

- **Undercollected or didn't register?** You likely owe the tax even though you didn't collect it. Calculate what you owe for the affected period.
- **Voluntary disclosure agreements (VDAs):** many states reduce or waive penalties (and limit how far back they look) if you come forward before they contact you. The Streamlined Sales Tax project has also been setting up a multistate voluntary disclosure program for remote sellers in member states. A CPA who handles sales tax can approach states anonymously on your behalf.
- **Overcollected?** You generally must either refund customers or remit it to the state; you can't keep it.
- **Filed late or skipped a zero return?** File it now; penalties for late zero returns are usually small if you act quickly.

#### You Mixed Personal and Business Money

1. Stop the bleeding: from today, business-only accounts for business.
2. Go back through the business account and tag every personal transaction as an **owner's draw**; go through personal accounts and tag business expenses paid personally as **owner's contributions** (or reimburse yourself from the business with a note).
3. Write a short memo for your records describing what happened and how you fixed it.
4. If it was extensive or went on for a long time, ask your CPA to review the books before you file, and consider whether it affects your liability protection (§8).

#### A Scary "Compliance" Letter or a Look-Alike Filing Service

The warning signs:

- An official-sounding name ("Business Compliance Division," "Corporate Records Service," "Annual Filing Center") that isn't actually your state
- A fee far above the state's real fee for the same thing, or a fee for something your state doesn't require at all
- A "due date" and urgent language
- Fine print saying "this is not a government agency" or "this is a solicitation"
- For trademarks: letters from "registries" or "monitoring services" that aren't the USPTO
- For BOI: demands to pay for FinCEN BOI filings that domestic companies no longer have to make

What to do: check your status and fees on the official state site (typed in, not from the letter), don't pay, and report it to your state's Secretary of State or attorney general and to the FTC at ReportFraud.ftc.gov. If you already paid, call your bank or card issuer about a dispute right away.

#### You Signed a Bad Contract

- **Read it again** for exit clauses: termination for convenience, notice periods, what's owed on termination.
- **Talk to the other side.** Many clients will amend a contract that's clearly unfair or unworkable, especially early. Put any change in writing, signed by both.
- **Perform carefully** while you work it out; breaching makes everything worse.
- **Get a lawyer** if the exposure is large (uncapped liability, large penalties, an IP grab, a non-compete).
- **Update your checklist** so the same clause never gets past you again (§24).

> [!IMPORTANT]
> **The common thread: dates, documents and daylight.** Write down every deadline, keep copies of everything, and deal with problems while they're small. Agencies and clients are almost always easier to work with when you contact them first.

> **Try It Yourself (15 mins):** Pick the snag above that worries you most. Write the first three things you'd do, who you'd call, and where the relevant documents are. Put that note in your formation folder.

### 38. Growing, Changing or Winding Down

At some point you'll check your six-month test from §1, and then a one-year test, and so on. (Priya's: by June 30 her consulting receipts were running above \$4,000 a month counting the Bright Basin project, but she had only 30 paying Pro teams, short of her goal of 50. Consulting covered her costs, so she kept going, focused on the product, and ended the year with 90 teams.) Whatever your numbers say, you have options.

#### Growing

- **Raise prices** before you add hours. It's the fastest lever most small businesses have.
- **Productize** what you do repeatedly: fixed-scope packages, templates, courses, software.
- **Get help** (§28): a bookkeeper first is often the best "hire," then contractors, then employees.
- **Revisit structure and taxes** yearly: the S-corp question (§7), retirement plans (§21), nexus in new states (§16), insurance limits (§25).
- **Bring in a partner** only with a serious operating agreement drafted by an attorney (§11).
- **Raising investment** usually means converting to (or forming) a C-corp and working with a startup attorney. That's a different path with its own guide-sized set of decisions.
- **Run it like a project:** goals, milestones, a backlog. The Pro Enough Guide to Project & Program Management has the tools.

#### Changing

- **Converting** an LLC to a corporation, adding members, or moving states are all possible; each has state filings and possible tax consequences. Talk to a CPA before, not after.
- **Selling the business:** buyers will want clean books, contracts that can be assigned, clear IP ownership, and good standing. The habits in this guide are exactly what makes a small business sellable.

#### Winding Down Properly

Sometimes the right move is to stop. Closing well protects you from lingering fees, taxes and liability.

1. **Decide and document.** Follow your operating agreement's dissolution provisions; for one member, a short written consent is enough. For several, a vote as the agreement requires.
2. **Finish or hand off client work**, and notify clients, vendors and platforms.
3. **Collect receivables and pay debts.** Creditors generally get paid before owners.
4. **Final tax filings.** For a single-member LLC, the final Schedule C goes on your personal return. A partnership or corporation files a final return (check the "final return" box). If you had employees, file final payroll returns and W-2s. File final sales tax returns and **close each state tax account**.
5. **Close the EIN account** with the IRS by letter (the IRS doesn't cancel EINs, but it can close the business account) once final returns are filed.
6. **File articles of dissolution** (or a certificate of cancellation) with your state, and withdraw any foreign registrations in other states. Some states require tax clearance first.
7. **Cancel** licenses, permits, the registered agent, insurance (consider whether you need "tail" coverage for E&O claims that arrive later), subscriptions and app store memberships.
8. **Distribute** any remaining assets to the owner(s), and close the bank accounts last.
9. **Keep the records** for at least the retention periods in §15.

An LLC you simply abandon doesn't go away: fees and franchise taxes can keep accruing in some states, and an abandoned entity can collect penalties or notices for years. Dissolve it properly.

> **Try It Yourself (10 mins):** Look up your state's LLC dissolution form and any tax-clearance requirement. Note them in your formation folder, even if you never need them. Future you will appreciate it.

---

## Appendix A: The "Pro Enough" Small Business Cheat Sheet

Figures are 2026 federal numbers unless noted. They change yearly; check IRS.gov. State items vary; check your state.

### Formation Checklist (Print Me)

| Step | Where | Notes | Done? |
|---|---|---|---|
| Write the six-month test (one revenue number, one customer number, a date) | Paper | §1, §38 | |
| Talk to 10+ potential customers; get money or a commitment | Real people | §3 | |
| Set a price with the rate formula | Spreadsheet | §4 | |
| Book a free SCORE or SBDC session | score.org, SBA locator | §5 | |
| Choose structure (default LLC for most solo businesses) | CPA if unsure | §6, §7 | |
| Clear the name: state, USPTO, web, domain, handles | SOS site, USPTO | §9 | |
| Register the domain | Registrar | §9 | |
| Choose a registered agent | You or a service | §10 | |
| File articles of organization (and any publication requirement) | Secretary of State | §10 | |
| Sign an operating agreement (designee clause for one member) | Template or attorney | §11 | |
| Get the EIN; save the CP 575 | irs.gov only | §12 | |
| Check FinCEN BOI status (domestic companies exempt as of 2026) | fincen.gov/boi | §12 | |
| Open business checking + tax savings; business card | Bank or credit union | §13 | |
| Record the capital contribution | Books | §13 | |
| Set up bookkeeping, chart of accounts, weekly habit | Software or spreadsheet | §14 | |
| Create record folders and backups | Computer + cloud | §15 | |
| Register for sales tax if you sell taxable items | State revenue department | §16 | |
| Register for state income tax estimates, if applicable | State revenue department | §18 | |
| Get local business license / home-occupation permit | City or county | §31 | |
| Buy insurance (GL, E&O, others as needed) | Broker | §25 | |
| Get a standard client agreement reviewed | Attorney | §24 | |
| Calculate set-aside %; automate transfers | `code/set_aside.py` | §18 | |
| Put every compliance date in a calendar | Calendar app | §36 | |
| App sellers: D-U-N-S, store enrollment as organization, privacy policy | Apple, Google | §27 | |

### Compliance Calendar (Fill In Your Dates)

| Obligation | Agency | Frequency | Due date(s) | Website | Last filed |
|---|---|---|---|---|---|
| Federal estimated tax | IRS | Quarterly | Apr 15, Jun 15, Sep 15, Jan 15 | irs.gov/payments | |
| State estimated tax | State revenue | Quarterly (usually) | | | |
| Federal income tax return (1040 + Schedule C, SE) | IRS | Annual | Apr 15 | | |
| State income tax return | State revenue | Annual | | | |
| Sales tax returns (file even if zero) | State revenue | Monthly / quarterly / annual | | | |
| LLC annual report or franchise tax | Secretary of State / tax agency | Annual (some biennial) | | | |
| Registered agent renewal | Agent service | Annual | | | |
| 1099-NEC to contractors and IRS | IRS | Annual | Jan 31 (next business day if weekend) | IRIS | |
| W-2s, Form 941 / 940 (if employees) | IRS, SSA | Quarterly / annual | | | |
| Business license and permits | City / county / state | Annual (usually) | | | |
| Insurance renewal | Insurer | Annual | | | |
| S-corp election (if chosen) | IRS (Form 2553) | Once | By Mar 15 for calendar-year existing entities | | |
| App store membership | Apple / Google | Annual (Apple) | | | |
| Domain renewal | Registrar | Annual | | | |

### Taxes at a Glance (2026)

| What | Number | Note |
|---|---|---|
| Self-employment tax | 15.3% (12.4% Social Security + 2.9% Medicare) on 92.35% of net profit | Social Security part stops at \$184,500 |
| Additional Medicare Tax | 0.9% | Above \$200,000 (single) |
| Deduction for half of SE tax | 50% of SE tax | On Form 1040 |
| Standard deduction | \$16,100 single, \$32,200 married filing jointly | |
| QBI deduction | Up to 20% of QBI | Threshold \$201,750 single / \$403,500 joint; \$400 minimum with \$1,000+ active QBI |
| Estimated tax safe harbor | 100% of last year's tax (110% if AGI over \$150,000, or \$75,000 if married filing separately), or 90% of this year's | Needed if you'll owe \$1,000+ |
| Standard mileage rate | 72.5¢ per business mile | Keep a log |
| Home office, simplified | \$5 per sq ft, up to 300 sq ft | Regular and exclusive use |
| De minimis safe harbor | \$2,500 per item or invoice | Without audited financials |
| Section 179 limit | About \$2.56 million | Limited to business income |
| Bonus depreciation | 100% | Property acquired after Jan 19, 2025 |
| Startup cost deduction | \$5,000 in year one, rest over 15 years | Phases down above \$50,000 |
| 1099-NEC threshold | \$2,000 (2026 payments) | Indexed after 2026 |
| 1099-K threshold | Over \$20,000 and over 200 transactions | Some states lower |
| Solo 401(k) deferral | \$24,500 (+\$8,000 at 50+; \$11,250 at 60–63) | Plus employer contribution |
| Defined contribution / SEP cap | \$72,000 | SEP ≈ 20% of net SE earnings |
| Cash method eligibility | Average gross receipts up to \$32 million | Most small businesses qualify |

### What You Want to Do → Where → Note

| Job | Where / how | Note |
|---|---|---|
| Check if a name is free | Secretary of State search + USPTO trademark search | State approval ≠ trademark clearance |
| Form an LLC | Secretary of State portal | Form at home unless you have a reason not to |
| Get an EIN | irs.gov (free) | Never pay a look-alike site |
| Elect S-corp | Form 2553 | 2 months 15 days after year start |
| Pay estimated tax | IRS Direct Pay or IRS Online Account | Save confirmation numbers |
| E-file 1099s | IRS IRIS portal | Collect W-9s first |
| Check your status | Secretary of State entity search | Do it every January |
| Report a scam mailer | State SOS or AG; ReportFraud.ftc.gov | Don't pay |
| Find a mentor | score.org | Free |
| Get advising | Local SBDC | Free |
| Understand an IRS notice | IRS "Understanding your notice" page | Then call a CPA or EA |
| Get a D-U-N-S Number for Apple | Apple Developer D-U-N-S lookup | Free; match the legal name exactly |
| Register a trademark | USPTO | \$350 per class base fee (2026) |
| Register a copyright | US Copyright Office (copyright.gov) | \$45 single / \$65 standard online |
| Estimate taxes | `python3 code/set_aside.py --profit N --prior-tax T --prior-agi A` | Planning only |

---

## Appendix B: The "Pro Enough" Glossary

### A

- **ABC test:** A strict worker-classification test used by some states for some purposes; a worker is an employee unless the business proves three conditions, including that the work is outside its usual course of business.
- **Accrual method:** Bookkeeping that records income when earned and expenses when incurred, regardless of when cash moves.
- **ACH (Automated Clearing House):** The US network for bank-to-bank electronic transfers; cheap and common for invoices.
- **Additional Medicare Tax:** An extra 0.9% Medicare tax on earnings above \$200,000 (single).
- **Administrative dissolution:** A state ending an entity's existence for failing to file reports or pay fees; often reversible by reinstatement.
- **AGI (Adjusted Gross Income):** Total income minus certain adjustments (like half of SE tax); used for many tax thresholds.
- **AGPL (GNU Affero General Public License):** A copyleft license that also covers software offered to users over a network.
- **Amazon, eBay, Etsy:** Large online marketplaces; as marketplace facilitators they collect sales tax on sales they handle.
- **Annual report:** A periodic state filing that keeps an entity's information current and in good standing.
- **Annualized income installment method:** A way to compute estimated tax penalties based on when income was actually earned (Form 2210, Schedule AI).
- **Apache 2.0:** A permissive open-source license with an explicit patent grant.
- **App Store Connect:** Apple's portal for submitting apps, signing agreements and setting up tax and banking.
- **App Store Small Business Program:** Apple's program offering a 15% commission to developers with up to \$1 million in prior-year proceeds.
- **Apple Developer Program:** Apple's paid membership for distributing apps on the App Store.
- **Articles of organization:** The document filed with a state to create an LLC (also called a certificate of formation or organization).
- **Assignment (of IP):** A written transfer of ownership of intellectual property from one party to another.
- **Assumed name:** See DBA.

### B

- **Beneficial ownership information (BOI):** Information about who owns or controls a company, reported to FinCEN under the Corporate Transparency Act; domestic companies are exempt under FinCEN's 2026 final rule.
- **BLS (Bureau of Labor Statistics):** Federal agency whose Occupational Employment and Wage Statistics (OEWS) data shows pay by occupation and area.
- **Bonus depreciation:** A tax rule allowing an immediate deduction of a percentage (now 100%) of qualifying property's cost.
- **Bookkeeping:** Recording and categorizing every business transaction.
- **BOP (Business Owner's Policy):** An insurance bundle of general liability and business property coverage, often with business-interruption coverage.
- **BSD license:** A family of permissive open-source licenses.
- **Business tax account:** An IRS online account for businesses to view and pay business taxes.

### C

- **Capital contribution:** Money or property an owner puts into the business; recorded as equity.
- **Cash method:** Bookkeeping that records income when received and expenses when paid.
- **C-corporation (C-corp):** A corporation taxed separately on its profits (21% federal rate), with shareholders taxed again on dividends.
- **CCPA (California Consumer Privacy Act):** California's comprehensive consumer privacy law (as amended); applies above certain size thresholds.
- **Change order:** A written, agreed change to a contract's scope, price or schedule.
- **Chargeback:** A card payment reversed by the customer's bank after a dispute.
- **Chart of accounts:** The list of categories used to sort business transactions.
- **Check-the-box:** IRS entity-classification rules (since 1997) that let eligible entities choose how they're taxed.
- **Claims-made policy:** Insurance that covers claims made while the policy is active.
- **Commingling:** Mixing personal and business money; weakens liability protection and books.
- **Common-law trademark rights:** Rights to a mark that arise from actual use, without registration, usually limited to the area of use.
- **Compliance calendar:** A list of every recurring filing and payment deadline.
- **COPPA (Children's Online Privacy Protection Act):** US law governing collection of personal information from children under 13.
- **Copyleft:** Licenses requiring derivative works to be shared under the same license (for example, GPL, CC BY-SA).
- **Copyright:** Legal protection for original creative works, automatic on creation.
- **Corporate Transparency Act (CTA):** The 2021 law creating BOI reporting.
- **Corporate veil:** The legal separation between a business entity and its owners.
- **CP 575:** The IRS letter confirming a newly assigned EIN.
- **CPA (Certified Public Accountant):** A state-licensed accountant.
- **Cyber liability insurance:** Coverage for data breaches, ransomware and related costs.

### D

- **Data safety form:** Google Play's required disclosure of an app's data practices.
- **DBA (Doing Business As):** A registered name a business uses other than its legal name; also called an assumed, trade or fictitious name.
- **De minimis safe harbor:** An election to deduct low-cost items (up to \$2,500 per item or invoice) immediately.
- **Delaware:** A state whose corporate law and courts are favored by venture investors; common for C-corps.
- **Demand letter:** A formal written request for payment before legal action.
- **Depreciation:** Deducting the cost of an asset over its useful life.
- **Designee clause:** An operating agreement provision naming who can act if the sole member can't.
- **Disregarded entity:** A single-member LLC that the IRS ignores for income tax by default; its profit goes on the owner's return.
- **Dissolution:** Formally ending a business entity with the state.
- **Distribution / owner's draw:** Money an owner takes out of the business.
- **Dun & Bradstreet (D&B):** The company that issues D-U-N-S Numbers.
- **D-U-N-S Number:** A nine-digit business identifier from Dun & Bradstreet; required for organization enrollment in Apple's developer program.

### E

- **EAR (Export Administration Regulations):** US rules controlling exports, including some software and encryption.
- **Economic nexus:** A sales tax obligation triggered by sales volume into a state, even without physical presence.
- **EFTPS (Electronic Federal Tax Payment System):** A Treasury payment system for federal taxes, now mainly for business taxes.
- **EIN (Employer Identification Number):** A nine-digit federal tax ID for businesses, free from the IRS.
- **Enrolled agent (EA):** A tax professional licensed by the IRS who can represent taxpayers.
- **E&O (Errors and Omissions) insurance:** See professional liability insurance.
- **Estimated tax:** Tax paid during the year on income without withholding, usually quarterly.
- **EULA (End User License Agreement):** The license terms a user accepts to use software.
- **E-Verify:** A federal online system for confirming employment eligibility; required for some employers in some states.
- **Exclusive use:** The home office requirement that the space be used only for business.

### F

- **FDIC (Federal Deposit Insurance Corporation):** Insures bank deposits up to legal limits.
- **FICA (Federal Insurance Contributions Act):** Social Security and Medicare taxes on wages.
- **Fictitious name:** See DBA.
- **FinCEN (Financial Crimes Enforcement Network):** The Treasury bureau that administers BOI reporting.
- **FLSA (Fair Labor Standards Act):** Federal law on minimum wage, overtime and related rules.
- **Foreign LLC:** An LLC registered to do business in a state other than the one where it was formed.
- **Form 1040 / 1040-ES:** The individual income tax return / the estimated tax vouchers and worksheet.
- **Form 1065:** The partnership tax return.
- **Form 1099-K:** Reports payments processed by payment platforms and marketplaces.
- **Form 1099-MISC:** Reports rents, royalties, prizes and other miscellaneous payments.
- **Form 1099-NEC:** Reports payments for services to non-employees.
- **Form 1120 / 1120-S:** The C-corporation / S-corporation tax returns.
- **Form 2210:** Computes the underpayment penalty for estimated tax.
- **Form 2553:** Elects S-corporation tax status.
- **Form 5500-EZ:** Annual return for one-participant retirement plans above an asset threshold.
- **Form 8822-B:** Notifies the IRS of a business address or responsible-party change.
- **Form 8832:** Elects an entity's tax classification.
- **Form 8995:** Computes the QBI deduction (simplified version).
- **Form 940 / 941 / 944:** Annual federal unemployment tax return / quarterly and annual employer payroll tax returns.
- **Form I-9:** Verifies an employee's identity and work eligibility.
- **Form SS-8:** Requests an IRS determination of worker status.
- **Form W-2:** Reports an employee's annual wages and withholding.
- **Form W-4:** An employee's federal withholding instructions.
- **Form W-9:** Gives a payer your legal name, tax classification and taxpayer ID.
- **Franchise tax:** A state tax or fee for the privilege of existing or doing business in the state (for example, California's \$800 minimum for LLCs).
- **FreshBooks:** Small-business invoicing and accounting software.
- **FTC (Federal Trade Commission):** Federal consumer protection and competition agency; takes fraud reports and publishes business guidance.
- **FUTA (Federal Unemployment Tax Act):** The federal unemployment tax employers pay.

### G

- **GDPR (General Data Protection Regulation):** The EU's data protection law.
- **General liability (GL) insurance:** Covers third-party bodily injury and property damage.
- **General partnership:** Two or more people in business together without forming an entity; no liability shield.
- **Good standing:** Status of an entity that's current on state filings and fees.
- **Google Play Console:** Google's portal for publishing Android apps on Google Play.
- **GPL (GNU General Public License):** A widely used copyleft open-source license.
- **Gross receipts:** Total business income before expenses.
- **Gross receipts test:** The average-annual-receipts test (\$32 million for 2026) that lets small businesses use the cash method and other simplifications.

### H

- **hledger / Ledger / Beancount:** Plain-text, double-entry accounting tools.
- **Hobby:** An activity not engaged in for profit; its income is taxable but its expenses aren't deductible.
- **Home office deduction:** Deduction for business use of part of a home (simplified or regular method).
- **Home-occupation permit:** A local permit for running a business from a residence.

### I

- **Indemnification:** A promise to cover another party's losses from certain claims.
- **Independent contractor:** A worker in business for themselves, not an employee.
- **Indie Hackers:** An online community of founders of small, often self-funded, businesses.
- **Information return:** A form reporting payments to the IRS (1099s, W-2s).
- **IRA (Individual Retirement Arrangement):** A personal tax-advantaged retirement account (traditional or Roth).
- **IRIS (Information Returns Intake System):** The IRS's free portal for e-filing 1099s.
- **IRS Direct Pay:** Free IRS system for paying individual taxes from a bank account.
- **IRS (Internal Revenue Service):** The US federal tax agency.
- **IRS Online Account:** The IRS's secure website for individuals to view balances and make payments.
- **ITIN (Individual Taxpayer Identification Number):** A tax ID for people who can't get an SSN.

### K

- **K-1 (Schedule K-1):** Reports each owner's share of a partnership's or S-corp's income.

### L

- **Landing page:** A single web page describing an offer, used to test interest before building.
- **Letter of intent:** A non-binding written statement of intent to do business.
- **Limitation of liability:** A contract clause capping how much one party can owe the other.
- **LLC (Limited Liability Company):** A state-law entity giving owners liability protection with flexible taxation.

### M

- **MACRS (Modified Accelerated Cost Recovery System):** The standard US tax depreciation system.
- **Manager-managed / member-managed:** Whether an LLC is run by appointed managers or by its owners.
- **Marketplace facilitator:** A platform that must collect and remit sales tax for third-party sellers.
- **Member:** An owner of an LLC.
- **Merchant of record:** The legal seller in a transaction, responsible for payments, taxes and refunds.
- **MicroConf:** Conferences and community for self-funded software founders.
- **Minimum viable offer:** The smallest thing you can sell now that delivers value and teaches you something.
- **MIT License:** A short, permissive open-source license.
- **Multi-member LLC:** An LLC with two or more owners; taxed as a partnership by default.
- **MVP (Minimum Viable Product):** The smallest product that lets you learn whether customers want it.

### N

- **NCUA (National Credit Union Administration):** Insures credit union deposits.
- **NDA (Non-Disclosure Agreement):** A contract to keep shared information confidential.
- **Net 30 (Net 15, Net 60):** Payment due 30 (15, 60) days after the invoice date.
- **Net profit:** Revenue minus expenses; the base for income tax and SE tax.
- **Nexus:** A connection with a state sufficient to create a tax obligation there.

### O

- **OBBBA (One Big Beautiful Bill Act):** The July 2025 federal tax law that changed QBI, 1099 thresholds, depreciation and more; this guide calls it "the 2025 tax law."
- **Occurrence policy:** Insurance covering incidents that happened while the policy was active.
- **Operating agreement:** An LLC's internal rulebook on ownership, management and money.
- **Organizer:** The person who files an LLC's articles.
- **Owner's draw:** See distribution.

### P

- **Partnership:** A business with two or more owners taxed as a pass-through on Form 1065.
- **Pass-through entity:** A business whose profit is taxed on the owners' returns, not at the entity level.
- **Patent:** Exclusive rights to an invention for a limited time, granted by the USPTO.
- **PayPal:** An online payment service and processor.
- **Personal guarantee:** An owner's promise to repay a business debt personally.
- **Piercing the veil:** A court disregarding an entity's separateness and holding owners personally liable.
- **PO (Purchase Order):** A buyer's internal authorization number, often required on invoices.
- **Pre-sale:** Selling a product before it exists to validate demand.
- **Privacy nutrition label:** Apple's App Store summary of an app's data collection.
- **Privacy policy:** A public statement of what personal data you collect and how you use it.
- **Proceeds:** What an app store pays the developer after its commission.
- **Product liability insurance:** Covers injury or damage caused by products you make or sell.
- **Professional liability insurance:** Covers claims that your professional work caused a loss; also called E&O.
- **Provisional patent application:** A lower-cost filing that holds a patent filing date for 12 months.
- **Publication requirement:** A state rule (such as New York's) requiring a new LLC to publish notice of its formation.

### Q

- **QBI (Qualified Business Income) deduction:** A deduction of up to 20% of pass-through business income (Section 199A), made permanent in 2025.
- **QuickBooks Online:** Widely used small-business accounting software from Intuit.

### R

- **Reasonable salary (compensation):** The market-rate pay an S-corp must pay owners who work in the business.
- **Recapture:** Previously deducted depreciation taxed as income when an asset is sold or its business use drops.
- **Reconcile:** Matching your books to bank and card statements.
- **Registered agent:** The person or company designated to receive legal papers and official mail for an entity.
- **Reinstatement:** Restoring a dissolved or delinquent entity to good standing.
- **Responsible party:** The individual who controls an entity, named on the EIN application.
- **Retainer:** A recurring fee for a set amount of work or availability.
- **Roth:** Retirement contributions made after tax, with qualified withdrawals tax-free.
- **Runway:** How long you can operate if revenue stops.

### S

- **SaaS (Software as a Service):** Software sold as an online subscription.
- **Safe harbor (estimated tax):** Payment levels that avoid the underpayment penalty regardless of final tax owed.
- **Sales tax permit:** State registration to collect sales tax (also called a seller's permit).
- **SBA (Small Business Administration):** The federal agency supporting small businesses.
- **SBDC (Small Business Development Center):** Free business advising centers funded partly by the SBA.
- **Schedule C:** The tax form reporting a sole proprietorship's or single-member LLC's profit or loss.
- **Schedule SE:** The tax form computing self-employment tax.
- **SCORE:** A nonprofit network of volunteer business mentors.
- **S-corporation (S-corp):** A tax election letting a corporation or LLC pass profits through to owners, who take a reasonable salary through payroll.
- **Secretary of State:** The state office that typically handles business entity filings.
- **Section 179:** A tax rule allowing immediate expensing of qualifying equipment.
- **Self-employment (SE) tax:** Social Security and Medicare tax on self-employment earnings.
- **SEP-IRA (Simplified Employee Pension):** An employer-funded retirement plan popular with the self-employed.
- **SIMPLE IRA:** A retirement plan for small employers with employees.
- **Single-member LLC:** An LLC with one owner.
- **Small claims court:** A simplified court for disputes under a state-set dollar limit.
- **Social Security wage base:** The cap on earnings subject to Social Security tax (\$184,500 in 2026).
- **Sole proprietorship:** An unincorporated business owned by one person.
- **Solo 401(k):** A 401(k) plan for a business owner with no employees other than a spouse.
- **South Dakota v. Wayfair:** The 2018 Supreme Court case allowing economic nexus for sales tax.
- **SOW (Statement of Work):** A document under a master contract describing a specific project's scope, schedule and price.
- **Square:** A payment processor and point-of-sale system.
- **SSN (Social Security Number):** The nine-digit federal identifier for individuals; give clients an EIN instead where you can.
- **SSTB (Specified Service Trade or Business):** Service fields (consulting, law, health and others) whose QBI deduction phases out at higher incomes.
- **Standard deduction:** A fixed deduction from income for taxpayers who don't itemize.
- **Standard mileage rate:** The IRS per-mile rate for deducting business driving.
- **Startup costs:** Expenses before a business begins operating; partly deductible in year one.
- **Statement of Information:** California's periodic LLC and corporation information filing.
- **Streamlined Sales Tax (SST):** A multistate agreement simplifying sales tax registration and administration.
- **Stripe:** A payment processor widely used for online card payments and subscriptions.

### T

- **Tail coverage:** Insurance that extends a claims-made policy's reporting period after it ends.
- **Taxpayer Advocate Service:** An independent IRS organization that helps taxpayers with unresolved problems.
- **Terms of service (ToS):** The rules users agree to when using a product.
- **Trade secret:** Valuable information protected by being kept secret.
- **Trademark:** A name, logo or slogan identifying the source of goods or services.

### U

- **Underpayment penalty:** An interest-like charge for not paying enough estimated tax on time.
- **Unemployment insurance (state):** A payroll tax employers pay to fund unemployment benefits.
- **Use tax:** Tax owed on taxable purchases when the seller didn't collect sales tax.
- **USPTO (United States Patent and Trademark Office):** The federal agency for patents and trademarks.

### V

- **Validation:** Testing whether customers will pay before investing heavily.
- **Value-based pricing:** Pricing based on the value delivered to the client rather than hours.
- **VAT / GST (Value-Added Tax / Goods and Services Tax):** Consumption taxes used in many countries outside the US.
- **Venture capital:** Investment in high-growth startups in exchange for equity.
- **Voluntary disclosure agreement (VDA):** A deal with a tax agency to come forward about past non-compliance with reduced penalties.

### W

- **Wave:** Small-business accounting and invoicing software.
- **Work made for hire:** Work whose copyright belongs to the employer or commissioning party by law (for contractors, only in certain categories and with a written agreement).
- **Workers' compensation:** Insurance covering employee work injuries; required in most states once you have employees.


### X

- **Xero:** Cloud accounting software for small businesses.

---

## Appendix C: Where to Learn More

### Official Sources (Start Here)

- **IRS Small Business and Self-Employed Tax Center** (irs.gov/businesses/small-businesses-self-employed): the official hub for everything in Part 3.
- **IRS Publications:** 334 (*Tax Guide for Small Business*), 583 (*Starting a Business and Keeping Records*), 505 (*Tax Withholding and Estimated Tax*), 587 (*Business Use of Your Home*), 946 (*How to Depreciate Property*) and 463 (*Travel, Gift, and Car Expenses*). Free and authoritative.
- **IRS Virtual Small Business Tax Workshop:** free video lessons on small-business tax basics.
- **SBA** (sba.gov): planning, launching and managing guides, plus the SBA Learning Platform's free courses and a locator for local help.
- **SCORE** (score.org): free mentoring and workshops.
- **America's SBDC** (americassbdc.org): find your local Small Business Development Center.
- **FinCEN BOI** (fincen.gov/boi): the current beneficial ownership rules.
- **USPTO** (uspto.gov): trademark search, filing, and scam warnings; patent basics and pro bono programs.
- **US Copyright Office** (copyright.gov): registration and plain-English circulars.
- **Streamlined Sales Tax** (streamlinedsalestax.org): member states and simplified registration.
- **Federation of Tax Administrators** (taxadmin.org) and **NASS** (nass.org): links to every state's tax agency and Secretary of State.
- **Department of Labor, Wage and Hour Division** (dol.gov/agencies/whd): worker classification and wage rules.
- **FTC Business Guidance** (ftc.gov/business-guidance): advertising, privacy, and business-scam warnings; report scams at ReportFraud.ftc.gov.
- **Taxpayer Advocate Service** (taxpayeradvocate.irs.gov): help when an IRS problem is stuck.
- **Apple Developer** and **Google Play Console** help centers: enrollment, D-U-N-S, tax and banking setup, privacy requirements.

### Books

- ***The Mom Test*** by Rob Fitzpatrick: how to talk to customers so they tell you the truth. The best short book on validation.
- ***The Lean Startup*** by Eric Ries (Crown): build-measure-learn and the minimum viable product.
- ***Company of One*** by Paul Jarvis: the case for staying small on purpose.
- ***The \$100 Startup*** by Chris Guillebeau: practical microbusiness stories and one-page plans.
- ***Start Small, Stay Small*** by Rob Walling: a developer's guide to launching small software products.
- ***Obviously Awesome*** by April Dunford: positioning, so customers understand what you sell.
- ***Profit First*** by Mike Michalowicz: a cash-management system built on separate accounts and percentages (a cousin of §13's tax account).
- ***Small Time Operator*** by Bernard B. Kamoroff: a long-running, plain-spoken guide to bookkeeping, taxes and the basics.
- **Nolo's small-business books**, including *Form Your Own Limited Liability Company* (Anthony Mancuso), *Working for Yourself* and *Deduct It!* (Stephen Fishman), and *Legal Guide for Starting & Running a Small Business* (Fred S. Steingold): clear legal and tax explanations for non-lawyers. Get the latest edition.
- ***J.K. Lasser's Small Business Taxes*** by Barbara Weltman: an annual, detailed tax reference.

### Communities and Channels

- **Your local SBDC, SCORE chapter and chamber of commerce:** workshops and people who know your state's quirks.
- **Indie Hackers** (indiehackers.com): founders of small, often software, businesses sharing numbers and lessons.
- **MicroConf:** conferences and community for self-funded software founders.
- **r/smallbusiness** and **r/freelance** on Reddit: real-world questions; verify anything tax- or law-related with official sources.
- **SBA, SCORE and IRS YouTube channels:** free webinars and explainers.

### Hands-On Practice

- Build your own version of Priya's spreadsheets: a cash forecast (§23), a compliance calendar (Appendix A), and a pricing model (§4).
- Run `code/set_aside.py` with three scenarios: a bad year, an expected year, a great year.
- Do a mock "formation week" on paper using your state's actual forms, without submitting anything.
- Take an SBDC or SCORE workshop on business plans or bookkeeping.

### Sibling Guides in the Pro Enough Series

- ***The "Pro Enough" Guide to Getting Your Money Organized: From Chaos to Clarity*** — bookkeeping systems and plain-text accounting.
- ***The "Pro Enough" Guide to Personal Finance & Wealth Building*** — retirement, investing and personal taxes.
- ***The "Pro Enough" Guide to Spreadsheets: From GridBuddy to Excel Power User*** — cash-flow and pricing models.
- ***The "Pro Enough" Guide to Project & Program Management*** — running projects and client work.
- ***The "Pro Enough" Cybersecurity Primer*** — protecting the accounts and data your business runs on.
- ***The "Pro Enough" Guide to Git & GitHub*** — versioning your code and your business documents.
- ***The "Pro Enough" Guide to Python*** — automate the boring parts of running a business.
