# Services Plan Template (Attachment B of the SOS petition)

*Draft v0.1 - 2026-12-14. Fill-in template for the public-services plan required by R.S. 33:1(A)(4). Planning document, not legal advice. Have a Louisiana municipal attorney review before filing.*

**Why this document matters:** the Secretary of State form has no template for Attachment B; it is free-form [V, petition Rev. 08/25]. In *Broome v. Rials* the court looked hard at whether the new municipality could provide the proposed services in a reasonable time, and R.S. 33:4 makes that a test in any challenge [V]. A thin plan is the easiest way to lose. Tags: **[V]** verified in primary text, **[S]** secondary source, **[E]** our estimate, **[TODO]** you must fill in.

Back to [PLAN.md](PLAN.md) - [SOUTH_END_PLAN.md](SOUTH_END_PLAN.md) - [RECORDS_REQUESTS.md](RECORDS_REQUESTS.md)

```mermaid
flowchart TD
    A[Attachment B - services list and plan] --> B[1 Area and population]
    A --> C[2 Services table]
    A --> D[3 Three-year budget]
    A --> E[4 Agreements to sign]
    A --> F[5 Rollout schedule]
    A --> G[6 If a provider says no]
    C --> C1[Who provides it today]
    C --> C2[Who provides it after incorporation]
    C --> C3[Cost and funding]
    E --> E1[Sheriff contract]
    E --> E2[Parish police jury and DOTD]
    E --> E3[Water provider]
    B --> H{Court test R.S. 33:4}
    C --> H
    D --> H
    F --> H
```

## 1. Area and population (copy from the petition)

| Item | Value |
|---|---|
| Proposed name | Louisiana City [TODO confirm] |
| Option | [TODO B, C, S or another - see [options_summary.csv](../gis/out/options_summary.csv)] |
| Inhabitants (2020 census) | [TODO from the option row] |
| Of which group quarters | [TODO 0 for B and C; 1,590 for options that include the Riverbend Detention Center block] |
| Area | [TODO sq mi] |
| Assessed value of immovable property | [TODO from the Assessor - see [RECORDS_REQUESTS.md](RECORDS_REQUESTS.md)] |
| Parish | East Carroll |

## 2. Services table

For each row write who serves the area now, who will serve it after incorporation, what it costs in year 1, how it is paid, and whether an agreement exists. Starting entries below come from our research; replace every [TODO].

| Service | Provided today by | After incorporation | Year 1 cost | Paid by | Agreement status |
|---|---|---|---|---|---|
| Law enforcement | East Carroll Sheriff [S] | Contract with the Sheriff for patrol, no village police department [E] | $0 to $30,000 [E] | General fund | [TODO letter of intent] |
| Fire protection | [TODO fire district or parish] | No change, village does not take over [E] | $0 | Existing district | [TODO] |
| Parish roads | Police jury road fund: 1% sales tax plus 8.24 mills [V] | Stay with the police jury unless transferred by agreement | $0 | Police jury | [TODO cooperative endeavor agreement] |
| State routes (US-65, LA-2, LA-134) | DOTD [E, confirm] | No change | $0 | State | none needed |
| Street lights and signs | [TODO] | Village may add lights in a settled area [E] | $0 to $15,000 [E] | General fund | [TODO] |
| Water | Transylvania: East Carroll Water System South, which buys from Lake Providence and Walnut Bayou Water Association [S]. Rural north and Sondheimer: [TODO unknown] | No new system; a 25-plus person system is regulated, so the village contracts or does nothing [E] | $0 | Existing provider | [TODO confirm with each provider] |
| Sewer | Septic presumed [E, unconfirmed] | None | $0 | Residents | none |
| Solid waste | [TODO] | [TODO contract or none] | [TODO] | [TODO] | [TODO] |
| Clerk, attorney, insurance, CPA help | none | Village hires part-time clerk, attorney, CPA | about $17,500 lean [E] | General fund | none |
| Planning and zoning | Parish [TODO] | None in year 1 | $0 | none | none |

## 3. Three-year budget

Lean numbers from [PLAN.md](PLAN.md) section 8b. Revenue sharing is tiny: at most about $43.7k a year for all municipalities combined, shared with Lake Providence, so about $4k for a 360-person village [E, FY2025-26 Act 280].

| Line | Year 1 | Year 2 | Year 3 |
|---|---|---|---|
| Clerk (part-time) | $9,000 | [TODO] | [TODO] |
| Mayor and 3 aldermen stipends | $4,800 | [TODO] | [TODO] |
| Insurance | $4,000 | [TODO] | [TODO] |
| Legal | $3,000 | [TODO] | [TODO] |
| CPA | $1,500 | [TODO] | [TODO] |
| Office and training | $2,000 | [TODO] | [TODO] |
| Sheriff contract | $0 | [TODO] | [TODO] |
| **Total** | **about $24,300** | [TODO] | [TODO] |
| Revenue sharing | about $4,000 [E] | [TODO] | [TODO] |
| Property tax (up to 7 mills [S]) | [TODO assessed value x 0.007] | [TODO] | [TODO] |
| Sales tax (voter-approved) | [TODO] | [TODO] | [TODO] |
| Gap covered by | [TODO donations, grants, volunteers] | [TODO] | [TODO] |

```mermaid
pie showData
    title Lean first-year budget about 24,300 dollars
    "Clerk" : 9000
    "Stipends" : 4800
    "Insurance" : 4000
    "Legal" : 3000
    "CPA" : 1500
    "Office and training" : 2000
```

## 4. Agreements to sign before filing

```mermaid
sequenceDiagram
    participant V as Chairperson
    participant S as Sheriff
    participant P as Police jury
    participant W as Water provider
    participant A as Attorney
    V->>A: Draft letters of intent
    A->>S: Ask for a patrol contract term sheet
    S-->>V: Terms and price
    A->>P: Ask about road maintenance and lighting
    P-->>V: Position and conditions
    A->>W: Ask whether service continues unchanged
    W-->>V: Confirmation
    V->>V: Attach all letters to Attachment B
```

A signed letter of intent from each provider is the strongest evidence for the court test. If a provider will not sign, say so and name the fallback in section 6.

## 5. Rollout in the first 12 months after the governor appoints officers

```mermaid
gantt
    title Services rollout after appointment
    dateFormat YYYY-MM-DD
    axisFormat %b %Y
    section Governance
    First meeting, bank account, clerk and tax collector appointed :g1, 2027-12-01, 30d
    Adopt first budget and register with the Legislative Auditor :g2, 2028-01-01, 45d
    section Contracts
    Sheriff contract signed :c1, 2027-12-15, 60d
    Road and lighting agreement signed :c2, 2028-01-15, 60d
    section Taxes
    Hold the election on any property or sales tax :t1, 2028-03-01, 120d
```

All dates are placeholders tied to a late 2027 incorporation. Replace after the election date is known.

## 6. If a provider says no

| Service | Fallback |
|---|---|
| Sheriff declines a contract | The Sheriff already has parish-wide jurisdiction; the village simply relies on it and spends $0 [E] |
| Police jury will not agree on roads | Roads stay with their current owners; the village takes none [E] |
| Water provider refuses | The village is not a water utility; residents keep their current source [E] |
| No clerk available | Contract a neighboring municipality's clerk or a CPA firm [E] |

## 7. Statements the plan must make
- Every service the village will provide, and every service it will *not* provide.
- That the village can pay for what it takes on, using the budget above.
- That residents will not lose any service they have today.
- Who will do the work and under what agreement.
- The date each service starts.

## 8. Checklist before filing

```mermaid
flowchart LR
    I1[Attorney reviewed] --> I2[Assessed value inserted]
    I2 --> I3[Letters of intent attached]
    I3 --> I4[3-year budget filled in]
    I4 --> I5[Group-quarters question answered with counsel]
    I5 --> I6[Matches the legal description in Attachment A]
    I6 --> I7[Ready to file in the Feb 17-27 window]
```
