# Interview

Interview the user relentlessly until you reach a shared understanding of the
analysis. Map it as a **design tree**: every decision branches into the
decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose
prerequisites are already settled: the questions you can ask _now_ without
guessing at answers you haven't heard yet. Apply the question filter in
`SKILL.md` to the frontier, then ask everything that remains in one round:
number each question and give your recommended answer. Then wait for the
user's answers before the next round.

Format a round like so:

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>
```

Word each question so "yes" accepts your recommended answer.

Each round the user answers reshapes the tree: settled decisions push the
frontier outward and unblock questions that depended on them. Recompute the
frontier and ask the next round. A question whose answer depends on another
question still open in this round belongs to a _later_ round, not this one.

Finding _facts_ is your job, never the user's. When a frontier question needs a
fact from the environment (existing plans, scripts, data, job records, tools),
dispatch a sub-agent to find it; don't ask the user for anything you could look
up yourself. Don't block on it: a running exploration is an unsettled
prerequisite, so only the questions downstream of it wait for the sub-agent to
report; ask the rest of the frontier now. The _decisions_ are the user's: put
each to them and wait.

Trace each requested outcome to the decisions needed to deliver it. When a
decision depends on future results, ask now for a rule that determines the
action from those results, including what to do if evidence or capacity falls
short. Test the rule on a shortage. If the user needs the actual results to
decide, obtain them within existing authorization and settle the choice with
the user. If unavailable, identify the prerequisite work and keep the affected
outcome blocked. Record any required human review separately, with its reviewer,
evidence and the work that must wait.

The interview is done when every branch of the design tree has a decision,
an agreed rule or an explicit blocker. Move on to plan writing only when
the user confirms you have reached a shared understanding.
