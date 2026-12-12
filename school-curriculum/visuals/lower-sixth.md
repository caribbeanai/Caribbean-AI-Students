# Lower sixth lesson visuals


Curriculum developed by Adrian Dunkley.

[Print the lesson visuals](lower-sixth.pdf) · [Year plan](../forms/lower-sixth/YEAR-PLAN.md)

Read the arrows from left to right. The numbered stops in the 3D scene show the core unit. Use the weekly line diagram to work through this week’s task.

## Term 1 · Search, prediction and neural networks

### Week 1

<details>
<summary>Place the decision in the workflow</summary>

![Turks and Caicos · visitor routing. Stops are Draw the journey links, Trace the model score, Hand off the decision.](art/unit-13.webp)

The route links show how stops connect. Follow data into the model, then follow its score to the person who reviews the route choice.

[Play the 3D GIF](art/unit-13.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=1#lesson-visuals)

```mermaid
flowchart LR
    A["Name the service decision"] --> B["Put a model score in the workflow"] --> C["Show who confirms the action"]
```

Map a regional ferry problem from passenger request to supervisor decision. Separate a route search from a delay estimate.

**Check your work.** Draw inputs, outputs and responsible person.

</details>

### Week 2

<details>
<summary>Draw the route graph</summary>

![Turks and Caicos · visitor routing. Stops are Draw the journey links, Trace the model score, Hand off the decision.](art/unit-13.webp)

The route links show how stops connect. Follow data into the model, then follow its score to the person who reviews the route choice.

[Play the 3D GIF](art/unit-13.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=2#lesson-visuals)

```mermaid
flowchart LR
    A["Mark stops as vertices"] --> B["Draw available routes as edges"] --> C["Explain one weight"]
```

Use five stops from a practice map, with distances on the edges. Compare the first path found with the least-cost path.

**Check your work.** A trace lists explored stops and total path cost.

</details>

### Week 3

<details>
<summary>Classify or cluster</summary>

![Turks and Caicos · visitor routing. Stops are Draw the journey links, Trace the model score, Hand off the decision.](art/unit-13.webp)

The route links show how stops connect. Follow data into the model, then follow its score to the person who reviews the route choice.

[Play the 3D GIF](art/unit-13.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=3#lesson-visuals)

```mermaid
flowchart LR
    A["Read the question about the records"] --> B["Look for known labels"] --> C["Choose classification or clustering"]
```

Sort a set of trips with reference delay labels, then group trips without them by observed features.

**Check your work.** Explain how training labels change the question.

</details>

### Week 4

<details>
<summary>Read a neuron</summary>

![Turks and Caicos · visitor routing. Stops are Draw the journey links, Trace the model score, Hand off the decision.](art/unit-13.webp)

The route links show how stops connect. Follow data into the model, then follow its score to the person who reviews the route choice.

[Play the 3D GIF](art/unit-13.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=4#lesson-visuals)

```mermaid
flowchart LR
    A["Multiply inputs by weights"] --> B["Add the bias"] --> C["Apply the activation"]
```

Multiply inputs by weights, add the bias and apply ReLU. Run one negative and one positive case.

**Check your work.** All three arithmetic steps are visible.

[Worked example](../diagrams/neural-network.png). Follow each input to the hidden layer and the queue score.

</details>

### Week 5

<details>
<summary>Trace the hidden layer</summary>

![Turks and Caicos · visitor routing. Stops are Draw the journey links, Trace the model score, Hand off the decision.](art/unit-13.webp)

The route links show how stops connect. Follow data into the model, then follow its score to the person who reviews the route choice.

[Play the 3D GIF](art/unit-13.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=5#lesson-visuals)

```mermaid
flowchart LR
    A["Compute the hidden activations"] --> B["Pass them to the output"] --> C["Trace the resulting score"]
```

Use the supplied diagram and compute h1 and h2. Explain what each line in the notebook takes as input.

**Check your work.** Same result on paper and in Python.

[Worked example](../diagrams/neural-network.png). Use the output of the hidden layer as the input to the output node.

</details>

### Week 6

<details>
<summary>Compare score and probability</summary>

![Turks and Caicos · visitor routing. Stops are Draw the journey links, Trace the model score, Hand off the decision.](art/unit-13.webp)

The route links show how stops connect. Follow data into the model, then follow its score to the person who reviews the route choice.

[Play the 3D GIF](art/unit-13.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=6#lesson-visuals)

```mermaid
flowchart LR
    A["Read the model score"] --> B["Compare predicted and observed frequencies"] --> C["Check before calling it a probability"]
```

Compare a raw queue score with labelled outcomes. Describe what would be needed for a probability estimate.

**Check your work.** Use units and the right name for the score.

</details>

### Week 7

<details>
<summary>Pick an operating boundary</summary>

![Turks and Caicos · visitor routing. Stops are Draw the journey links, Trace the model score, Hand off the decision.](art/unit-13.webp)

The route links show how stops connect. Follow data into the model, then follow its score to the person who reviews the route choice.

[Play the 3D GIF](art/unit-13.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=7#lesson-visuals)

```mermaid
flowchart LR
    A["Compare threshold candidates"] --> B["Count misses and false flags"] --> C["Choose an operating point with staff"]
```

Decide which queue scores should go to a supervisor. Trace the equality case with a written rule.

**Check your work.** A second learner can recover the same review queue.

</details>

### Week 8

<details>
<summary>Observe where data came from</summary>

![Turks and Caicos · visitor routing. Stops are Draw the journey links, Trace the model score, Hand off the decision.](art/unit-13.webp)

The route links show how stops connect. Follow data into the model, then follow its score to the person who reviews the route choice.

[Play the 3D GIF](art/unit-13.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=8#lesson-visuals)

```mermaid
flowchart LR
    A["Find who collected each input"] --> B["Record time and unit"] --> C["Ask where records are missing"]
```

Add a poor-weather practice batch. Consider whether the first model saw equivalent conditions.

**Check your work.** A separate row reports the new condition and error count.

</details>

### Week 9

<details>
<summary>Trace a generated message</summary>

![Turks and Caicos · visitor routing. Stops are Draw the journey links, Trace the model score, Hand off the decision.](art/unit-13.webp)

The route links show how stops connect. Follow data into the model, then follow its score to the person who reviews the route choice.

[Play the 3D GIF](art/unit-13.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=9#lesson-visuals)

```mermaid
flowchart LR
    A["Trace the prompt and source"] --> B["Read the draft claim"] --> C["Verify before sending"]
```

Draw a separate branch for a source-bound passenger message. Include evidence, missing facts and human review.

**Check your work.** No action is assigned to an unverified generated claim.

</details>

### Week 10

<details>
<summary>Assemble a system sketch</summary>

![Turks and Caicos · visitor routing. Stops are Draw the journey links, Trace the model score, Hand off the decision.](art/unit-13.webp)

The route links show how stops connect. Follow data into the model, then follow its score to the person who reviews the route choice.

[Play the 3D GIF](art/unit-13.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=10#lesson-visuals)

```mermaid
flowchart LR
    A["Sketch data, model and action"] --> B["Mark where evidence is checked"] --> C["Add the human handoff"]
```

Combine a route graph, numeric prediction and source-based reply with labelled boundaries.

**Check your work.** Reviewers can identify a method and its owner at each point.

</details>

### Week 11

<details>
<summary>Trace a new hidden layer</summary>

![Turks and Caicos · visitor routing. Stops are Draw the journey links, Trace the model score, Hand off the decision.](art/unit-13.webp)

The route links show how stops connect. Follow data into the model, then follow its score to the person who reviews the route choice.

[Play the 3D GIF](art/unit-13.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=11#lesson-visuals)

```mermaid
flowchart LR
    A["Recalculate each hidden node"] --> B["Trace the output on a new input"] --> C["Compare with your first working"]
```

Work a new hidden layer on paper after feedback. Compare its output with an executable cell.

**Check your work.** A trace states what would change the decision.

</details>

### Week 12

<details>
<summary>Term 1 check</summary>

![Turks and Caicos · visitor routing. Stops are Draw the journey links, Trace the model score, Hand off the decision.](art/unit-13.webp)

The route links show how stops connect. Follow data into the model, then follow its score to the person who reviews the route choice.

[Play the 3D GIF](art/unit-13.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=12#lesson-visuals)

```mermaid
flowchart LR
    A["Choose the task type"] --> B["Trace the required step"] --> C["Explain what the score permits"]
```

Present a fresh routing and neural-network exercise. Ask where the person takes over and why.

**Check your work.** Mark arithmetic, method choice and handoff separately.

</details>

## Term 2 · Probability, sample size and uncertainty

### Week 13

<details>
<summary>Observe the base rate</summary>

![Cayman Islands · marine alerts. Stops are Count observed events, Cross alerts with events, Explain a rate.](art/unit-14.webp)

A buoy can send a score to an alert rule. Count actual events and issued alerts separately to see why precision and recall can differ.

[Play the 3D GIF](art/unit-14.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=13#lesson-visuals)

```mermaid
flowchart LR
    A["Count actual events"] --> B["Divide by all observed cases"] --> C["Record the base rate"]
```

Use the Cayman Islands practice counts. Write expected events among all trips before looking at flags.

**Check your work.** Correct numerator, denominator and population.

</details>

### Week 14

<details>
<summary>Fill all four cells</summary>

![Cayman Islands · marine alerts. Stops are Count observed events, Cross alerts with events, Explain a rate.](art/unit-14.webp)

A buoy can send a score to an alert rule. Count actual events and issued alerts separately to see why precision and recall can differ.

[Play the 3D GIF](art/unit-14.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=14#lesson-visuals)

```mermaid
flowchart LR
    A["Cross actual class with alert"] --> B["Enter all four counts"] --> C["Check the sum against the total"]
```

Build a confusion matrix from the total event and flag counts. Check cells sum to all trips.

**Check your work.** Four checked counts and a written consistency check.

</details>

### Week 15

<details>
<summary>Switch the condition</summary>

![Cayman Islands · marine alerts. Stops are Count observed events, Cross alerts with events, Explain a rate.](art/unit-14.webp)

A buoy can send a score to an alert rule. Count actual events and issued alerts separately to see why precision and recall can differ.

[Play the 3D GIF](art/unit-14.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=15#lesson-visuals)

```mermaid
flowchart LR
    A["Start with actual positives for recall"] --> B["Start with predicted positives for precision"] --> C["Compare the denominators"]
```

Calculate event given flag and flag given event using the same counts. Explain the difference to a harbour officer.

**Check your work.** Two correct conditional probabilities with denominators.

</details>

### Week 16

<details>
<summary>Hold recall fixed</summary>

![Cayman Islands · marine alerts. Stops are Count observed events, Cross alerts with events, Explain a rate.](art/unit-14.webp)

A buoy can send a score to an alert rule. Count actual events and issued alerts separately to see why precision and recall can differ.

[Play the 3D GIF](art/unit-14.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=16#lesson-visuals)

```mermaid
flowchart LR
    A["Hold recall and false-positive rate fixed"] --> B["Change the event base rate"] --> C["Calculate what happens to precision"]
```

Simulate the same recall at a lower base rate. Compare how many flags are true and how many require review.

**Check your work.** A row relates the base rate to staff workload.

</details>

### Week 17

<details>
<summary>An interval by hand</summary>

![Cayman Islands · marine alerts. Stops are Count observed events, Cross alerts with events, Explain a rate.](art/unit-14.webp)

A buoy can send a score to an alert rule. Count actual events and issued alerts separately to see why precision and recall can differ.

[Play the 3D GIF](art/unit-14.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=17#lesson-visuals)

```mermaid
flowchart LR
    A["Find successes and total"] --> B["Work the Wilson centre and radius"] --> C["Report the interval endpoints"]
```

Use the printed Wilson formula with p, n and z on a four-out-of-five example.

**Check your work.** Substitute the values before reporting both bounds.

[Worked example](../diagrams/wilson-by-hand.png). The Wilson interval runs from its calculated centre minus the radius to the centre plus the radius.

</details>

### Week 18

<details>
<summary>Same rate, different evidence</summary>

![Cayman Islands · marine alerts. Stops are Count observed events, Cross alerts with events, Explain a rate.](art/unit-14.webp)

A buoy can send a score to an alert rule. Count actual events and issued alerts separately to see why precision and recall can differ.

[Play the 3D GIF](art/unit-14.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=18#lesson-visuals)

```mermaid
flowchart LR
    A["Check both event counts"] --> B["Compare uncertainty at the same rate"] --> C["Explain why the widths differ"]
```

Calculate Wilson limits for four out of five and 40 out of 50. Compare width and sample conditions.

**Check your work.** Both intervals and a claim limited to the samples.

</details>

### Week 19

<details>
<summary>Check the spreadsheet</summary>

![Cayman Islands · marine alerts. Stops are Count observed events, Cross alerts with events, Explain a rate.](art/unit-14.webp)

A buoy can send a score to an alert rule. Count actual events and issued alerts separately to see why precision and recall can differ.

[Play the 3D GIF](art/unit-14.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=19#lesson-visuals)

```mermaid
flowchart LR
    A["Fill spreadsheet numerators and totals"] --> B["Compare with a hand calculation"] --> C["Check what blank cells mean"]
```

Trace the intermediate terms in the Wilson tab. Try a missing event count and a valid zero-success case.

**Check your work.** Record which scenarios produce a valid interval.

</details>

### Week 20

<details>
<summary>Repeated trips</summary>

![Cayman Islands · marine alerts. Stops are Count observed events, Cross alerts with events, Explain a rate.](art/unit-14.webp)

A buoy can send a score to an alert rule. Count actual events and issued alerts separately to see why precision and recall can differ.

[Play the 3D GIF](art/unit-14.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=20#lesson-visuals)

```mermaid
flowchart LR
    A["Identify trips that share a vessel"] --> B["Keep dependence visible"] --> C["Choose an analysis unit"]
```

Group vessel examples by identifier. Ask which trips share conditions and how this affects evidence.

**Check your work.** A sampling plan lists the unit and kept-together groups.

</details>

### Week 21

<details>
<summary>Uncertainty by location</summary>

![Cayman Islands · marine alerts. Stops are Count observed events, Cross alerts with events, Explain a rate.](art/unit-14.webp)

A buoy can send a score to an alert rule. Count actual events and issued alerts separately to see why precision and recall can differ.

[Play the 3D GIF](art/unit-14.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=21#lesson-visuals)

```mermaid
flowchart LR
    A["Count each location separately"] --> B["Show uncertainty with group sizes"] --> C["Limit the comparison"]
```

Compare two practice sites with different counts and rates. Preserve the distinct numbers.

**Check your work.** A comparison includes groups, intervals and sample notes.

</details>

### Week 22

<details>
<summary>Write a reviewed finding</summary>

![Cayman Islands · marine alerts. Stops are Count observed events, Cross alerts with events, Explain a rate.](art/unit-14.webp)

A buoy can send a score to an alert rule. Count actual events and issued alerts separately to see why precision and recall can differ.

[Play the 3D GIF](art/unit-14.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=22#lesson-visuals)

```mermaid
flowchart LR
    A["State the observed rate and interval"] --> B["Explain its practical meaning"] --> C["Mark a review condition"]
```

Give a short evidence note with base rate, precision and the uncertainty around recall.

**Check your work.** The conclusion is limited to a justified population.

</details>

### Week 23

<details>
<summary>Rework a probability and its interval</summary>

![Cayman Islands · marine alerts. Stops are Count observed events, Cross alerts with events, Explain a rate.](art/unit-14.webp)

A buoy can send a score to an alert rule. Count actual events and issued alerts separately to see why precision and recall can differ.

[Play the 3D GIF](art/unit-14.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=23#lesson-visuals)

```mermaid
flowchart LR
    A["Find the denominator error"] --> B["Recompute the rate and interval"] --> C["Test on a different set of counts"]
```

Correct one conditional probability and one interval result. Try a fresh rare-event example unaided.

**Check your work.** Show the revision and a second worked answer.

</details>

### Week 24

<details>
<summary>Term 2 check</summary>

![Cayman Islands · marine alerts. Stops are Count observed events, Cross alerts with events, Explain a rate.](art/unit-14.webp)

A buoy can send a score to an alert rule. Count actual events and issued alerts separately to see why precision and recall can differ.

[Play the 3D GIF](art/unit-14.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=24#lesson-visuals)

```mermaid
flowchart LR
    A["Read a fresh alert table"] --> B["Calculate the requested quantities"] --> C["Explain one uncertainty"]
```

Use an unseen marine monitoring exercise with a small group. Ask for a metric, interval and bounded recommendation.

**Check your work.** Mark substitution and interpretation separately.

</details>

## Term 3 · Keep the final test independent

### Week 25

<details>
<summary>Name train, validate and test</summary>

![Guyana and French Guiana · river transport. Stops are Group trips by vessel, Choose on validation, Open the test once.](art/unit-15.webp)

The coloured trays keep related trips together. Choose the rule using validation results while the test tray stays closed.

[Play the 3D GIF](art/unit-15.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=25#lesson-visuals)

```mermaid
flowchart LR
    A["Assign training rows"] --> B["Choose a candidate on validation"] --> C["Reserve test for final evaluation"]
```

Label three sample envelopes and decide which can change a model setting.

**Check your work.** A dated split sheet explains each data role.

[Worked example](../diagrams/train-and-test.png). In this two-way example the reserve is for scoring. Add a separate validation split when you must choose a model.

</details>

### Week 26

<details>
<summary>Prevent leakage</summary>

![Guyana and French Guiana · river transport. Stops are Group trips by vessel, Choose on validation, Open the test once.](art/unit-15.webp)

The coloured trays keep related trips together. Choose the rule using validation results while the test tray stays closed.

[Play the 3D GIF](art/unit-15.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=26#lesson-visuals)

```mermaid
flowchart LR
    A["Find shared vessels and future fields"] --> B["Group rows and remove leaks"] --> C["Record the split"]
```

Sort candidate fields into before and after a decision. Group related rows before splitting.

**Check your work.** Flag an incident report created after the outcome.

</details>

### Week 27

<details>
<summary>Compare candidate thresholds</summary>

![Guyana and French Guiana · river transport. Stops are Group trips by vessel, Choose on validation, Open the test once.](art/unit-15.webp)

The coloured trays keep related trips together. Choose the rule using validation results while the test tray stays closed.

[Play the 3D GIF](art/unit-15.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=27#lesson-visuals)

```mermaid
flowchart LR
    A["Score candidates on validation"] --> B["Compare costs at each cutoff"] --> C["Choose a rule before opening test"]
```

Calculate validation results at 6 and 8 and apply the stated tie rule.

**Check your work.** A reproducible rule chooses the same threshold.

</details>

### Week 28

<details>
<summary>Freeze the choice</summary>

![Guyana and French Guiana · river transport. Stops are Group trips by vessel, Choose on validation, Open the test once.](art/unit-15.webp)

The coloured trays keep related trips together. Choose the rule using validation results while the test tray stays closed.

[Play the 3D GIF](art/unit-15.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=28#lesson-visuals)

```mermaid
flowchart LR
    A["Record model version and cutoff"] --> B["Save the validation decision"] --> C["Keep the test closed"]
```

Record the selected threshold and code version. Ask another pupil to keep the reserve examples.

**Check your work.** A signed-off scoring plan and metric definitions.

</details>

### Week 29

<details>
<summary>Open the test once</summary>

![Guyana and French Guiana · river transport. Stops are Group trips by vessel, Choose on validation, Open the test once.](art/unit-15.webp)

The coloured trays keep related trips together. Choose the rule using validation results while the test tray stays closed.

[Play the 3D GIF](art/unit-15.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=29#lesson-visuals)

```mermaid
flowchart LR
    A["Use the frozen choice"] --> B["Score the reserved test once"] --> C["Report all results"]
```

Score the separate river site. Keep the original threshold and report misses and false alerts.

**Check your work.** A held-out report shows its weak score and denominator.

</details>

### Week 30

<details>
<summary>Check the shift</summary>

![Guyana and French Guiana · river transport. Stops are Group trips by vessel, Choose on validation, Open the test once.](art/unit-15.webp)

The coloured trays keep related trips together. Choose the rule using validation results while the test tray stays closed.

[Play the 3D GIF](art/unit-15.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=30#lesson-visuals)

```mermaid
flowchart LR
    A["Compare size and features by site"] --> B["Check performance after the shift"] --> C["Name what needs fresh evidence"]
```

Compare features by period and site. Propose a reason for the shift that can be tested.

**Check your work.** One feature summary and a follow-up measurement.

</details>

### Week 31

<details>
<summary>Use grouped validation</summary>

![Guyana and French Guiana · river transport. Stops are Group trips by vessel, Choose on validation, Open the test once.](art/unit-15.webp)

The coloured trays keep related trips together. Choose the rule using validation results while the test tray stays closed.

[Play the 3D GIF](art/unit-15.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=31#lesson-visuals)

```mermaid
flowchart LR
    A["Keep each vessel in one fold"] --> B["Repeat across grouped folds"] --> C["Summarise variation in scores"]
```

Build two folds by route. Explain what crosses between train and validation and what stays together.

**Check your work.** A split record a partner can audit.

</details>

### Week 32

<details>
<summary>Compare with the baseline</summary>

![Guyana and French Guiana · river transport. Stops are Group trips by vessel, Choose on validation, Open the test once.](art/unit-15.webp)

The coloured trays keep related trips together. Choose the rule using validation results while the test tray stays closed.

[Play the 3D GIF](art/unit-15.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=32#lesson-visuals)

```mermaid
flowchart LR
    A["Run the baseline and model"] --> B["Use the same test groups"] --> C["Compare uncertainty and errors"]
```

Score the manual method on exactly the held-out rows. State which report can be trusted independently.

**Check your work.** Both sets of predictions and a shared outcome vector.

</details>

### Week 33

<details>
<summary>Design a second site test</summary>

![Guyana and French Guiana · river transport. Stops are Group trips by vessel, Choose on validation, Open the test once.](art/unit-15.webp)

The coloured trays keep related trips together. Choose the rule using validation results while the test tray stays closed.

[Play the 3D GIF](art/unit-15.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=33#lesson-visuals)

```mermaid
flowchart LR
    A["Name a second site and period"] --> B["Set test criteria in advance"] --> C["Describe the sample you need"]
```

Choose a different local river or route with a comparable event label. Register the method before collecting it.

**Check your work.** A new test plan names sampling period, owner and limits.

</details>

### Week 34

<details>
<summary>Defend reproducibility</summary>

![Guyana and French Guiana · river transport. Stops are Group trips by vessel, Choose on validation, Open the test once.](art/unit-15.webp)

The coloured trays keep related trips together. Choose the rule using validation results while the test tray stays closed.

[Play the 3D GIF](art/unit-15.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=34#lesson-visuals)

```mermaid
flowchart LR
    A["Share version, data and split"] --> B["Ask a classmate to repeat"] --> C["Explain any mismatch"]
```

Hand another pupil the evaluation files. Ask them to explain one missed event and independently obtain the same score.

**Check your work.** Replication and one explanation are marked individually.

</details>

### Week 35

<details>
<summary>Final practice paper</summary>

![Guyana and French Guiana · river transport. Stops are Group trips by vessel, Choose on validation, Open the test once.](art/unit-15.webp)

The coloured trays keep related trips together. Choose the rule using validation results while the test tray stays closed.

[Play the 3D GIF](art/unit-15.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=35#lesson-visuals)

```mermaid
flowchart LR
    A["Mark the weak skill"] --> B["Solve a different case"] --> C["Compare the steps with the feedback"]
```

Sit the lower sixth paper. Redo one uncertainty or evaluation question with different values.

**Check your work.** Compare both answers against the mark scheme.

</details>

### Week 36

<details>
<summary>Year-end handover</summary>

![Guyana and French Guiana · river transport. Stops are Group trips by vessel, Choose on validation, Open the test once.](art/unit-15.webp)

The coloured trays keep related trips together. Choose the rule using validation results while the test tray stays closed.

[Play the 3D GIF](art/unit-15.gif) · [Open this week on the curriculum page](https://caribbeanaiassociation.com/high-school-ai-curriculum?form=lower-sixth&week=36#lesson-visuals)

```mermaid
flowchart LR
    A["Package model, baseline and checks"] --> B["Record what cannot be inferred"] --> C["Hand over the test protocol"]
```

Deliver model card, baseline, frozen split, scores and limitations. Give a five-minute defence.

**Check your work.** One falsifiable condition for a further trial.

</details>
