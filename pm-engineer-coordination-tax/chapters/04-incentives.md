# The economics of sandbagging

An engineer who finishes a week’s work on Monday has a choice. Tell the manager now, or wait until Friday. What happens the next time she finishes early depends on how the manager responds the first time.

[Santiago Valdarrama describes developers](https://www.linkedin.com/posts/svpino_a-ton-of-developers-are-sandbagging-and-lying-share-7541143007396405248-FvwO/) who, in his account, can finish their assigned work in a fraction of the time they report. They depend on other people to decide what goes into the backlog. Once it’s empty, they worry that management will conclude the team needs fewer people.

Valdarrama calls deliberately hiding that spare capacity **sandbagging**. His conversations offer a reason someone might do it. They don’t establish how common it is.

A company can also produce the same delay when every person reports their time honestly.

## Three ways to spend Monday afternoon

Consider the spreadsheet problem from the introduction. A customer uploads a file containing the date **03/04/2026**. The customer means March 4. The software records April 3. The engineer wants to show the customer a preview that spells out “April 3” and asks whether that’s the right date before saving it.

Imagine three versions of the same week.

**The engineer hides the time she saved.** The last time she finished early, her manager asked whether the team still needed two engineers. This time she keeps the original Friday deadline. Nobody hears about the date problem.

**The engineer speaks up and gets stuck.** Her manager agrees the idea is worth testing. The product manager asks for examples before approving a change. Support needs permission to share customer files. The team that reviews requests for customer data meets on Friday. By the end of the week, four people have worked on the request and no customer has seen a preview.

**The engineer can run a limited test.** The team has already agreed that engineers can test interface ideas with volunteers using invented data. She builds a preview on Monday and asks a customer to try it on Tuesday. A separate review is still required before the software can change any stored dates.

The second team had a sound reason to protect customer files. It lost time because the process for accessing those files also blocked a test that could use invented data.

## Why the distinction matters

In the first two versions of the week, the manager sees the same result on Friday. The assigned work is complete and no customer has tried the preview. What the manager should do next depends on why the test never happened.

In the first case, the manager needs to make early completion worth reporting. One way is to give the engineer time to pursue a customer problem she has identified and recognize her for the result. In the second case, the manager needs to spell out which decisions the engineer can make herself and which risks require review.

In the third version, the customer has already tried the preview by Tuesday. Even if the customer finds it confusing, the team has learned enough to try a different design before Friday. That chance to learn is part of what the first two teams gave up.
