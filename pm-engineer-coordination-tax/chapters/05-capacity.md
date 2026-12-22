# When the tax reaches 100%

Start with an engineer who can build one useful change each week. The team can decide on one change, review one and get one into customers’ hands. Now let AI raise the engineer’s capacity to ten while every other limit stays fixed.

The team still ships one. **All nine additional changes per week are potential output the team cannot use.** The engineer may spend the time waiting, stockpile unfinished work or wisely avoid starting it. The customer sees the same release rate in each case.

![At a build capacity of ten, clearing one, two, five or ten changes a week leaves 100%, 89%, 56% or 0% of the potential gain unused.](../figures/capacity.png)

## What the percentage means

Let **B** be weekly build capacity after AI and **C** the maximum number of changes the rest of the organization can select, review and release in a week. Both start at one. Assume B is greater than one and C stays at least one. The sustainable rate is the smaller of B and C.

**Share of the gain lost = (B − min(B, C)) / (B − 1)**

If build capacity rises to ten and the rest of the team doubles capacity to two, output doubles. That is a real improvement. It still leaves eight of nine additional changes unrealized, or 89% of the possible gain. At a fixed capacity of two, speeding up coding again to 20 increases the lost fraction to 18 of 19, or 95%.

That is how the coordination tax can approach 100% even at a company reporting productivity gains. The denominator is the **extra capacity AI made possible**. A 100% tax on that gain says nothing about the fraction of the workday spent in meetings.

## When the label is justified

The model assumes enough valuable work, comparable changes, stable quality and a sustained bottleneck. It counts only changes reaching users. If a team uses the extra time to prevent outages, lower costs or make one release far more valuable, the count misses real gains. If there are only two useful changes to make, the constraint is demand.

We would attribute an observed shortfall to coordination only after showing that changing who decides, or how reviews happen, unlocks useful output at comparable quality. The chart assumes that condition by construction. Applying it to the GitHub estimates in Chapter 1 or the job descriptions in Chapter 3 would turn different units into a fictitious measurement.

The model has a practical implication. If the team can already build ten and clear two, another doubling of coding speed buys no additional releases. Finding a way to clear a third useful change buys a 50% increase.
