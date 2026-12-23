# Money, pricing and reconciliation

Use when calculating prices, taxes, costs, allocations, currency conversions or totals.

## Define the accounting rule

- Name the currency, precision, storage unit, date, liable party and applicable policy. Keep quantities, rates and monetary amounts distinct. Use exact decimal arithmetic or scaled integers with explicit conversion.
- Identify where rounding occurs and the treatment of ties, negative values, discounts and refunds. Confirm local accounting rules before choosing a default. Avoid implicit binary floating-point conversions.
- Specify how allocation residuals are distributed. Make the tie breaker deterministic and verify conservation of the original amount.
- Separate current ownership, historical attribution and the party responsible for payment. Record exchange rate, source and effective time when converting currencies.

## Build independent examples

For a project that rounds each line to cents with ties away from zero, two lines of 10.005 each become 10.01 and sum to 20.02. Rounding the raw total instead gives 20.01. The corresponding credit of −10.005 becomes −10.01. Adapt these examples to the project's actual policy.

Test zero, large values, sign changes, half-unit boundaries and multiple currencies. A missing amount must remain distinguishable from a known zero.

**Evidence.** Reconcile visible line items, stored totals, dashboards and exports using the same filters, snapshot, currency and period. Derive expected results independently of the production calculation.
