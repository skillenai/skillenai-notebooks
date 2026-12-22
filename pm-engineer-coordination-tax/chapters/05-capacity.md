# Ten improvements built, one approved

Suppose a team has a long list of small improvements customers want. Before it adopted AI, its engineer could finish one improvement a week. A manager reviewed it on Friday, approved it and made it available to customers.

Now suppose AI lets the engineer finish ten improvements a week. The manager still has time to review only one. Team policy requires approval for each change.

**The engineer can build nine more improvements each week. Customers get exactly as many as before.**

That’s what a 100% coordination tax means in this example. The team still delivers its original one improvement. It loses 100% of the opportunity to deliver nine more. The percentage tells us nothing about how much of the engineer’s day she spends in meetings.

## What if the manager approves two changes?

Customers now get two improvements a week instead of one. The team has doubled its output. How much of the opportunity has it used?

Of the nine additional improvements the engineer could build, just one more reaches customers each week. Eight of the nine remain unused. Eight divided by nine is **89%**.

| Weekly approvals | Improvements customers receive | Extra improvements compared with before AI | Share of the nine extras still out of reach |
| ---: | ---: | ---: | ---: |
| 1 | 1 | 0 | 9 of 9 (100%) |
| 2 | 2 | 1 | 8 of 9 (89%) |
| 5 | 5 | 4 | 5 of 9 (56%) |
| 10 | 10 | 9 | 0 of 9 (0%) |

![Each row starts with one existing improvement and nine possible extras. Clearing one, two, five or ten changes weekly leaves 100%, 89%, 56% or 0% of the extra capacity unused.](../figures/capacity.png)

The first block in every row is the improvement the team could already ship. Only the other nine blocks count toward the potential gain. The gray blocks show how much of that gain goes unused.

## Where should the team invest next?

Suppose the manager can approve two changes a week. Upgrading the coding tool so the engineer can build twenty instead of ten still leaves customers with two. Giving the engineer authority to release one additional low-risk change each week would bring the total to three.

That’s the practical reason to identify the step that limits delivery. In this example, a small change to the approval policy would accomplish more than another doubling of coding speed.

## When the calculation would be misleading

We invented these numbers to isolate the effect of one approval rule. We assumed that every improvement was equally useful, met the same quality standard and could safely reach customers once approved.

Real teams have other ways to use the time. An engineer might prevent an outage or make one feature substantially better. A reviewer might catch a mistake that would have damaged customer records. Counting changes would miss those benefits.

We have no estimate of the coordination tax at any of the companies in this report. To measure it, we’d need to see what the same team could deliver if it changed the rule while maintaining quality. The next chapter describes one way to run that test.
