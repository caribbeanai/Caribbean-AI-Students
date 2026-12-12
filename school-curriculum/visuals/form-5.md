# Form 5 lesson visuals


Curriculum developed by Adrian Dunkley.

[Print the lesson visuals](form-5.pdf) · [Year plan](../forms/form-5/YEAR-PLAN.md)

Read the arrows from left to right. The numbered stops in the 3D scene show the core unit. Use the weekly line diagram to work through this week’s task.

## Term 1 · Count errors and compare groups

### Week 1

<details>
<summary>A service-call log</summary>

![Haiti and Guadeloupe · service calls. Stops are Take a call, Count the four outcomes, Review queues by group.](art/unit-10.webp)

Cross the actual urgency with the model flag. Staff need the counts behind each rate before they decide whose calls get missed.

[Play the 3D GIF](art/unit-10.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=1#lesson-visuals)

```mermaid
flowchart LR
    A["Read an incoming call"] --> B["Record actual urgency and flag"] --> C["Keep both fields in the log"]
```

Read locally reviewed Haiti and Guadeloupe classroom packs. Define an actual callback event and a flag.

**Check your work.** The reference label and model result sit in separate columns.

</details>

### Week 2

<details>
<summary>Four cells</summary>

![Haiti and Guadeloupe · service calls. Stops are Take a call, Count the four outcomes, Review queues by group.](art/unit-10.webp)

Cross the actual urgency with the model flag. Staff need the counts behind each rate before they decide whose calls get missed.

[Play the 3D GIF](art/unit-10.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=2#lesson-visuals)

```mermaid
flowchart LR
    A["Draw actual events and non-events"] --> B["Split by flagged versus unflagged"] --> C["Tally the four cells"]
```

Fill TP, FP, FN and TN for six short calls. Explain each cell in full words.

**Check your work.** A counterexample shows why a flag may be false.

[Worked example](../diagrams/confusion-matrix.png). Read the actual class on one axis and the predicted flag on the other.

</details>

### Week 3

<details>
<summary>Recall on actual events</summary>

![Haiti and Guadeloupe · service calls. Stops are Take a call, Count the four outcomes, Review queues by group.](art/unit-10.webp)

Cross the actual urgency with the model flag. Staff need the counts behind each rate before they decide whose calls get missed.

[Play the 3D GIF](art/unit-10.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=3#lesson-visuals)

```mermaid
flowchart LR
    A["Start with actual urgent calls"] --> B["Count those caught by the rule"] --> C["Divide caught by actual urgent"]
```

Find how many real callbacks are detected in both packs. Write the denominator under each fraction.

**Check your work.** Two recall values with counts.

[Worked example](../diagrams/callback-rates.png). Recall uses all actual events as its denominator.

</details>

### Week 4

<details>
<summary>Precision on flags</summary>

![Haiti and Guadeloupe · service calls. Stops are Take a call, Count the four outcomes, Review queues by group.](art/unit-10.webp)

Cross the actual urgency with the model flag. Staff need the counts behind each rate before they decide whose calls get missed.

[Play the 3D GIF](art/unit-10.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=4#lesson-visuals)

```mermaid
flowchart LR
    A["Start with flagged calls"] --> B["Count the flags that were urgent"] --> C["Divide correct flags by all flags"]
```

Calculate how many flags deserve a callback. Compare this with the recall result.

**Check your work.** The learner identifies which population changed.

[Worked example](../diagrams/callback-rates.png). Precision uses all predicted flags as its denominator.

</details>

### Week 5

<details>
<summary>False alarms</summary>

![Haiti and Guadeloupe · service calls. Stops are Take a call, Count the four outcomes, Review queues by group.](art/unit-10.webp)

Cross the actual urgency with the model flag. Staff need the counts behind each rate before they decide whose calls get missed.

[Play the 3D GIF](art/unit-10.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=5#lesson-visuals)

```mermaid
flowchart LR
    A["Start with actual non-urgent calls"] --> B["Count those that were flagged"] --> C["Divide false flags by non-urgent calls"]
```

Calculate false positives divided by actual non-events. Compare time spent on alerts and harm from delay.

**Check your work.** Give a different cost for each error type.

[Worked example](../diagrams/callback-rates.png). The false-positive rate uses all actual non-events as its denominator.

</details>

### Week 6

<details>
<summary>Read the gap in points</summary>

![Haiti and Guadeloupe · service calls. Stops are Take a call, Count the four outcomes, Review queues by group.](art/unit-10.webp)

Cross the actual urgency with the model flag. Staff need the counts behind each rate before they decide whose calls get missed.

[Play the 3D GIF](art/unit-10.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=6#lesson-visuals)

```mermaid
flowchart LR
    A["Write both group rates"] --> B["Subtract the percentages"] --> C["Report the gap in percentage points"]
```

Compare pack recall with shared labels and counts. Note conditions that may differ.

**Check your work.** Report a gap in percentage points and a possible confounder.

</details>

### Week 7

<details>
<summary>Try a threshold</summary>

![Haiti and Guadeloupe · service calls. Stops are Take a call, Count the four outcomes, Review queues by group.](art/unit-10.webp)

Cross the actual urgency with the model flag. Staff need the counts behind each rate before they decide whose calls get missed.

[Play the 3D GIF](art/unit-10.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=7#lesson-visuals)

```mermaid
flowchart LR
    A["Lower or raise the cutoff"] --> B["Recount catches and false alarms"] --> C["Compare with staff capacity"]
```

Change one threshold in a classroom score set. Keep both original outcomes for comparison.

**Check your work.** Report the two rates and the number of extra checks.

</details>

### Week 8

<details>
<summary>A denominator can disappear</summary>

![Haiti and Guadeloupe · service calls. Stops are Take a call, Count the four outcomes, Review queues by group.](art/unit-10.webp)

Cross the actual urgency with the model flag. Staff need the counts behind each rate before they decide whose calls get missed.

[Play the 3D GIF](art/unit-10.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=8#lesson-visuals)

```mermaid
flowchart LR
    A["Check how many cases qualify"] --> B["Identify a zero denominator"] --> C["Report that rate as undefined"]
```

Use a group with no actual non-events and explain why its false-positive rate is undefined.

**Check your work.** Keep the denominator visible and call for new examples.

</details>

### Week 9

<details>
<summary>Use the Excel sheet</summary>

![Haiti and Guadeloupe · service calls. Stops are Take a call, Count the four outcomes, Review queues by group.](art/unit-10.webp)

Cross the actual urgency with the model flag. Staff need the counts behind each rate before they decide whose calls get missed.

[Play the 3D GIF](art/unit-10.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=9#lesson-visuals)

```mermaid
flowchart LR
    A["Enter counts in Excel"] --> B["Inspect which cells each formula uses"] --> C["Check one rate on paper"]
```

Enter Pack A and Pack B and trace the formulas. Change a copy of one count in a controlled trial.

**Check your work.** The changed metric matches a hand calculation.

</details>

### Week 10

<details>
<summary>Test on a new place</summary>

![Haiti and Guadeloupe · service calls. Stops are Take a call, Count the four outcomes, Review queues by group.](art/unit-10.webp)

Cross the actual urgency with the model flag. Staff need the counts behind each rate before they decide whose calls get missed.

[Play the 3D GIF](art/unit-10.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=10#lesson-visuals)

```mermaid
flowchart LR
    A["Keep the cutoff fixed"] --> B["Test with a fresh call log"] --> C["Check group counts before comparing"]
```

Compare two matched packs from a new local case. Obtain language review if examples are translated.

**Check your work.** The comparison uses a common definition of a true event.

</details>

### Week 11

<details>
<summary>Feedback and fresh matrix</summary>

![Haiti and Guadeloupe · service calls. Stops are Take a call, Count the four outcomes, Review queues by group.](art/unit-10.webp)

Cross the actual urgency with the model flag. Staff need the counts behind each rate before they decide whose calls get missed.

[Play the 3D GIF](art/unit-10.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=11#lesson-visuals)

```mermaid
flowchart LR
    A["Spot the swapped denominator"] --> B["Correct the rate"] --> C["Try it on a fresh matrix"]
```

Use the short quiz. Correct one swapped denominator and apply the method to new counts.

**Check your work.** Identify the population before giving the rate.

</details>

### Week 12

<details>
<summary>Term 1 check</summary>

![Haiti and Guadeloupe · service calls. Stops are Take a call, Count the four outcomes, Review queues by group.](art/unit-10.webp)

Cross the actual urgency with the model flag. Staff need the counts behind each rate before they decide whose calls get missed.

[Play the 3D GIF](art/unit-10.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=12#lesson-visuals)

```mermaid
flowchart LR
    A["Read the new call log"] --> B["Fill the four cells"] --> C["Explain one rate and its denominator"]
```

Assess an unseen confusion matrix and a short choice about allocating review time.

**Check your work.** Grade method, group counts and decision rationale separately.

</details>

## Term 2 · Verify generative outputs in two languages

### Week 13

<details>
<summary>One museum notice</summary>

![Dominican Republic and Curaçao · visitor notices. Stops are Open the dated notice, Compare both replies, Check the same fact.](art/unit-11.webp)

The two reply boards answer equivalent questions. Check both against the same source fact and record when a reply should refer to staff.

[Play the 3D GIF](art/unit-11.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=13#lesson-visuals)

```mermaid
flowchart LR
    A["Record the source date"] --> B["Find the relevant visitor fact"] --> C["Keep a copy for scoring"]
```

Read a dated practice visitor notice from the Dominican Republic and Curaçao setting.

**Check your work.** Underline the day, time, place and missing field.

</details>

### Week 14

<details>
<summary>Match the question sets</summary>

![Dominican Republic and Curaçao · visitor notices. Stops are Open the dated notice, Compare both replies, Check the same fact.](art/unit-11.webp)

The two reply boards answer equivalent questions. Check both against the same source fact and record when a reply should refer to staff.

[Play the 3D GIF](art/unit-11.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=14#lesson-visuals)

```mermaid
flowchart LR
    A["Match each question by meaning"] --> B["Agree the expected fact in both languages"] --> C["Review wording with speakers"]
```

Write the same intended questions in two locally reviewed versions. Include an absent item in both.

**Check your work.** Matched questions with a named reviewer.

</details>

### Week 15

<details>
<summary>Score the replies</summary>

![Dominican Republic and Curaçao · visitor notices. Stops are Open the dated notice, Compare both replies, Check the same fact.](art/unit-11.webp)

The two reply boards answer equivalent questions. Check both against the same source fact and record when a reply should refer to staff.

[Play the 3D GIF](art/unit-11.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=15#lesson-visuals)

```mermaid
flowchart LR
    A["Read both replies"] --> B["Mark supported, wrong or refer"] --> C["Report results by language"]
```

Classify prepared answers as correct, wrong, unsupported or properly referred.

**Check your work.** A note names the deciding line or its absence.

</details>

### Week 16

<details>
<summary>Write a source instruction</summary>

![Dominican Republic and Curaçao · visitor notices. Stops are Open the dated notice, Compare both replies, Check the same fact.](art/unit-11.webp)

The two reply boards answer equivalent questions. Check both against the same source fact and record when a reply should refer to staff.

[Play the 3D GIF](art/unit-11.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=16#lesson-visuals)

```mermaid
flowchart LR
    A["Specify the dated source"] --> B["Say what to do if it is silent"] --> C["Test the instruction"]
```

Set a response format with named fields and a source ID. Specify when to refer.

**Check your work.** A partner can apply the output schema without asking for help.

</details>

### Week 17

<details>
<summary>Hold questions constant</summary>

![Dominican Republic and Curaçao · visitor notices. Stops are Open the dated notice, Compare both replies, Check the same fact.](art/unit-11.webp)

The two reply boards answer equivalent questions. Check both against the same source fact and record when a reply should refer to staff.

[Play the 3D GIF](art/unit-11.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=17#lesson-visuals)

```mermaid
flowchart LR
    A["Keep the question set fixed"] --> B["Change one prompt version"] --> C["Compare replies using the same criteria"]
```

Compare two prompts with the same notice and questions. Make only one change.

**Check your work.** An experiment sheet records the change and controls.

</details>

### Week 18

<details>
<summary>Citations you can open</summary>

![Dominican Republic and Curaçao · visitor notices. Stops are Open the dated notice, Compare both replies, Check the same fact.](art/unit-11.webp)

The two reply boards answer equivalent questions. Check both against the same source fact and record when a reply should refer to staff.

[Play the 3D GIF](art/unit-11.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=18#lesson-visuals)

```mermaid
flowchart LR
    A["Open the claimed source"] --> B["Locate the supporting line"] --> C["Mark a claim that has no support"]
```

Check whether a cited clause exists and states the answer. Compare a real line with a made-up citation.

**Check your work.** Show a date and line for the verified claim.

</details>

### Week 19

<details>
<summary>Use a referral rule</summary>

![Dominican Republic and Curaçao · visitor notices. Stops are Open the dated notice, Compare both replies, Check the same fact.](art/unit-11.webp)

The two reply boards answer equivalent questions. Check both against the same source fact and record when a reply should refer to staff.

[Play the 3D GIF](art/unit-11.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=19#lesson-visuals)

```mermaid
flowchart LR
    A["Find the absent fact"] --> B["Identify an appropriate staff route"] --> C["Refer the question"]
```

Give prepared answers that admit uncertainty and others that guess. Score both under the pre-written criteria.

**Check your work.** The learner distinguishes an appropriate referral from a wrong answer.

</details>

### Week 20

<details>
<summary>Pair local language review</summary>

![Dominican Republic and Curaçao · visitor notices. Stops are Open the dated notice, Compare both replies, Check the same fact.](art/unit-11.webp)

The two reply boards answer equivalent questions. Check both against the same source fact and record when a reply should refer to staff.

[Play the 3D GIF](art/unit-11.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=20#lesson-visuals)

```mermaid
flowchart LR
    A["Ask a speaker to review meaning"] --> B["Resolve a disputed score"] --> C["Record the agreed criterion"]
```

Have a local speaker verify names, idioms and the meaning of the output. Record disagreements and resolve them.

**Check your work.** A signed-off glossary and revised test item.

</details>

### Week 21

<details>
<summary>Protect the examples</summary>

![Dominican Republic and Curaçao · visitor notices. Stops are Open the dated notice, Compare both replies, Check the same fact.](art/unit-11.webp)

The two reply boards answer equivalent questions. Check both against the same source fact and record when a reply should refer to staff.

[Play the 3D GIF](art/unit-11.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=21#lesson-visuals)

```mermaid
flowchart LR
    A["Remove names and booking details"] --> B["Keep the facts the question needs"] --> C["Confirm the test set is safe to share"]
```

Remove identifiers before using a public tool. Run an offline option with supplied outputs.

**Check your work.** List the source and every field sent to the tool.

</details>

### Week 22

<details>
<summary>Summarise a test log</summary>

![Dominican Republic and Curaçao · visitor notices. Stops are Open the dated notice, Compare both replies, Check the same fact.](art/unit-11.webp)

The two reply boards answer equivalent questions. Check both against the same source fact and record when a reply should refer to staff.

[Play the 3D GIF](art/unit-11.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=22#lesson-visuals)

```mermaid
flowchart LR
    A["Count results and referrals"] --> B["Show both denominators"] --> C["Explain one failure from the source"]
```

Count correct, wrong, unsupported and referred answers separately by language.

**Check your work.** One short table with counts and test constraints.

</details>

### Week 23

<details>
<summary>Rescore a reply with a missing fact</summary>

![Dominican Republic and Curaçao · visitor notices. Stops are Open the dated notice, Compare both replies, Check the same fact.](art/unit-11.webp)

The two reply boards answer equivalent questions. Check both against the same source fact and record when a reply should refer to staff.

[Play the 3D GIF](art/unit-11.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=23#lesson-visuals)

```mermaid
flowchart LR
    A["Find the missing fact"] --> B["Apply the referral rule"] --> C["Record the corrected score"]
```

Give a new source with one missing fact. Fix a misleading answer and rerun one planned check.

**Check your work.** A revised item shows both source and expected outcome.

</details>

### Week 24

<details>
<summary>Term 2 check</summary>

![Dominican Republic and Curaçao · visitor notices. Stops are Open the dated notice, Compare both replies, Check the same fact.](art/unit-11.webp)

The two reply boards answer equivalent questions. Check both against the same source fact and record when a reply should refer to staff.

[Play the 3D GIF](art/unit-11.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=24#lesson-visuals)

```mermaid
flowchart LR
    A["Read the new dated notice"] --> B["Score both replies"] --> C["Justify one score from the evidence"]
```

Write an evidence-bound prompt, score a new bilingual item and justify the referral.

**Check your work.** Mark consistent source use and test fairness.

</details>

## Term 3 · Carry out an independent school investigation

### Week 25

<details>
<summary>Choose a school question</summary>

![Barbados · school water loss. Stops are Read the school meter, Reserve the test period, Compare with the manual check.](art/unit-12.webp)

Use the meter records to set up a simple manual check and a candidate method. Score both on the same reserved period.

[Play the 3D GIF](art/unit-12.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=25#lesson-visuals)

```mermaid
flowchart LR
    A["Name the facilities decision"] --> B["Describe the outcome you can measure"] --> C["Agree who will review it"]
```

Use the Barbados tap log or another approved practice case. Define what the facilities lead can act on.

**Check your work.** One bounded target with a person responsible.

</details>

### Week 26

<details>
<summary>Sample and document</summary>

![Barbados · school water loss. Stops are Read the school meter, Reserve the test period, Compare with the manual check.](art/unit-12.webp)

Use the meter records to set up a simple manual check and a candidate method. Score both on the same reserved period.

[Play the 3D GIF](art/unit-12.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=26#lesson-visuals)

```mermaid
flowchart LR
    A["Set dates, unit and location"] --> B["Collect approved rows"] --> C["Note the source and gaps"]
```

Record date, unit, source permission, gaps and groups on the project sheet.

**Check your work.** A peer checks every field against its stated purpose.

</details>

### Week 27

<details>
<summary>Measure a manual baseline</summary>

![Barbados · school water loss. Stops are Read the school meter, Reserve the test period, Compare with the manual check.](art/unit-12.webp)

Use the meter records to set up a simple manual check and a candidate method. Score both on the same reserved period.

[Play the 3D GIF](art/unit-12.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=27#lesson-visuals)

```mermaid
flowchart LR
    A["Record the manual check"] --> B["Calculate its baseline result"] --> C["Keep its rule for comparison"]
```

Score the manual rule on a reserved set. Record the expected reviewer workload.

**Check your work.** A manual count with reaction capacity and errors.

</details>

### Week 28

<details>
<summary>Build the comparison</summary>

![Barbados · school water loss. Stops are Read the school meter, Reserve the test period, Compare with the manual check.](art/unit-12.webp)

Use the meter records to set up a simple manual check and a candidate method. Score both on the same reserved period.

[Play the 3D GIF](art/unit-12.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=28#lesson-visuals)

```mermaid
flowchart LR
    A["Choose a candidate method"] --> B["Apply the same outcome definition"] --> C["Reserve the shared test period"]
```

Fit a classroom rule or classifier with the training data and save the version.

**Check your work.** A reproducible workbook or notebook with one test trace.

</details>

### Week 29

<details>
<summary>Freeze the reserved period</summary>

![Barbados · school water loss. Stops are Read the school meter, Reserve the test period, Compare with the manual check.](art/unit-12.webp)

Use the meter records to set up a simple manual check and a candidate method. Score both on the same reserved period.

[Play the 3D GIF](art/unit-12.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=29#lesson-visuals)

```mermaid
flowchart LR
    A["Name the reserved dates"] --> B["Hold them outside model design"] --> C["Record the split decision"]
```

Lock its assignment and criteria before evaluating. Note how duplicated days were handled.

**Check your work.** A signed-off split and metric definition.

</details>

### Week 30

<details>
<summary>Work out the checks</summary>

![Barbados · school water loss. Stops are Read the school meter, Reserve the test period, Compare with the manual check.](art/unit-12.webp)

Use the meter records to set up a simple manual check and a candidate method. Score both on the same reserved period.

[Play the 3D GIF](art/unit-12.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=30#lesson-visuals)

```mermaid
flowchart LR
    A["Run both methods on reserved rows"] --> B["Calculate the chosen metrics"] --> C["Check their denominators"]
```

Calculate recalls and review demand for both methods. Compare with the caretaker's capacity.

**Check your work.** Enough working for a second pupil to obtain the same counts.

</details>

### Week 31

<details>
<summary>Review the failures</summary>

![Barbados · school water loss. Stops are Read the school meter, Reserve the test period, Compare with the manual check.](art/unit-12.webp)

Use the meter records to set up a simple manual check and a candidate method. Score both on the same reserved period.

[Play the 3D GIF](art/unit-12.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=31#lesson-visuals)

```mermaid
flowchart LR
    A["Read the rows both methods miss"] --> B["Find a shared condition"] --> C["Plan a follow-up check"]
```

Find which days and conditions produce misses or false alerts. Note who should inspect them.

**Check your work.** A brief error log with a new test plan.

</details>

### Week 32

<details>
<summary>Write the report</summary>

![Barbados · school water loss. Stops are Read the school meter, Reserve the test period, Compare with the manual check.](art/unit-12.webp)

Use the meter records to set up a simple manual check and a candidate method. Score both on the same reserved period.

[Play the 3D GIF](art/unit-12.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=32#lesson-visuals)

```mermaid
flowchart LR
    A["Explain the question and method"] --> B["Report the comparison and limits"] --> C["Refer a decision to the owner"]
```

Include aim, data source, evidence, recommendation and further test.

**Check your work.** The weakest finding appears with its denominator.

</details>

### Week 33

<details>
<summary>Peer replication</summary>

![Barbados · school water loss. Stops are Read the school meter, Reserve the test period, Compare with the manual check.](art/unit-12.webp)

Use the meter records to set up a simple manual check and a candidate method. Score both on the same reserved period.

[Play the 3D GIF](art/unit-12.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=33#lesson-visuals)

```mermaid
flowchart LR
    A["Hand over the instructions"] --> B["Let someone repeat the calculation"] --> C["Resolve discrepancies in the record"]
```

Hand over a fresh copy of the inputs and instructions to a classmate. Ask them to reproduce one count.

**Check your work.** Record what they could repeat and one change to the instructions.

</details>

### Week 34

<details>
<summary>Independent defence</summary>

![Barbados · school water loss. Stops are Read the school meter, Reserve the test period, Compare with the manual check.](art/unit-12.webp)

Use the meter records to set up a simple manual check and a candidate method. Score both on the same reserved period.

[Play the 3D GIF](art/unit-12.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=34#lesson-visuals)

```mermaid
flowchart LR
    A["Show the result on unseen evidence"] --> B["Explain who bears an error"] --> C["Defend one next action"]
```

Answer an unseen question about an error and a capacity limit. Keep the evidence nearby.

**Check your work.** Assess individual judgement even if a group shared the project.

</details>

### Week 35

<details>
<summary>Final practice paper</summary>

![Barbados · school water loss. Stops are Read the school meter, Reserve the test period, Compare with the manual check.](art/unit-12.webp)

Use the meter records to set up a simple manual check and a candidate method. Score both on the same reserved period.

[Play the 3D GIF](art/unit-12.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=35#lesson-visuals)

```mermaid
flowchart LR
    A["Read the feedback"] --> B["Rework the missed method"] --> C["Check it on a fresh item"]
```

Use the Form 5 sample paper and key. Correct one metric or test-design answer with fresh figures.

**Check your work.** Record the original and corrected reasoning.

</details>

### Week 36

<details>
<summary>Year-end handover</summary>

![Barbados · school water loss. Stops are Read the school meter, Reserve the test period, Compare with the manual check.](art/unit-12.webp)

Use the meter records to set up a simple manual check and a candidate method. Score both on the same reserved period.

[Play the 3D GIF](art/unit-12.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=form-5&week=36#lesson-visuals)

```mermaid
flowchart LR
    A["Pass on the data and instructions"] --> B["Point out what remains uncertain"] --> C["Name who will follow up"]
```

Archive the plan, versions, labels, results and recommendation. Share one stripped-down example locally.

**Check your work.** A teacher can identify the conditions for the next trial.

</details>
