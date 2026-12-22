# Which decisions can engineers make for themselves?

The spreadsheet example gives us a specific rule to test. Before an engineer can show a customer a proposed fix, the product manager wants to see a real file that caused the problem. Since customer files contain private information, the engineer must wait for a reviewer to authorize access.

Would a made-up spreadsheet work just as well for the first test?

## Find out what the team is waiting for

Start by asking the engineer to reconstruct the last time a customer reported that the software had mistaken March 4 for April 3. In our example, the week looks like this.

| When | What happened |
| --- | --- |
| Monday morning | The engineer proposes showing customers the dates in words before they save the file. The product manager asks for an example of the error. |
| Monday afternoon | Support finds a customer file and requests approval to share it. |
| Friday morning | A privacy reviewer approves a copy with identifying details removed. The product manager sees the error and agrees to a test. |
| Friday afternoon | The engineer builds the preview and schedules a customer test for next week. |

Writing the code twice as fast would save part of Friday afternoon. Permission to use an invented example on Monday could save most of the week.

One slow request might be unusual. For the next few weeks, record when each similar request arrived, who needed to make a decision, how long that decision took and when a customer first tried the proposed change. Include requests still waiting for a decision.

## Give the engineer one specific permission

For low-risk changes to the import screen, let engineers show volunteers a working example using invented data without first getting the product manager’s approval. Leave the rules for accessing real customer files and releasing software unchanged.

If the team has enough comparable requests, randomly assign half to the new process. Handle the rest as usual. Track each request for the same amount of time.

## Check two results separately

**Did customers get to try an idea sooner?** For each group, count how many requests led to a customer test within seven days. Divide by all requests in that group, including those still waiting. If the new group reaches customers sooner, the team has found a way to speed up testing.

**Did the software get better?** Keep following each request. Record whether the team released a fix, changed the design or dropped the idea after the test. For the date preview, check whether customers who use it import dates correctly more often. Compare similar imports with and without the preview. Count errors discovered later, even when the customer never contacted support.

A faster test might reveal that customers routinely click through the preview without reading it. In that case, the team has learned to try another design. It still owes customers a fix.

## Decide what to keep

If the new rule gets useful feedback sooner, check that it hasn’t shifted a week of work onto support staff or exposed customer data. If those checks hold, keep the rule for this kind of test. Then look at where the next delay occurs. Perhaps customers can now try the preview on Tuesday, but a finished fix still waits a month for release.

The engineer who finished early on Monday can now answer a question the team used to debate on Friday. **When customers see “April 3” spelled out, do they catch the mistake?**
