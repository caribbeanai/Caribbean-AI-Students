# Form 4

14–15 years, indicative · 44 core unit hours · CSEC-aligned preparation

Frame a labelled decision, inspect missingness and test a model against a baseline. Pair spreadsheet and code routes. Ask every student to show the split before grading model accuracy.

[36-week plan](YEAR-PLAN.md) · [Student workbook and practice exam (PDF)](student-workbook.pdf) · [Quizzes](quizzes.md) · [Teacher marking key](marking-key.md)

Curriculum developed by Adrian Dunkley. The figures, model replies and exercises are classroom practice data. Use the teacher's approved sources for real services or decisions.

[Weekly lesson visuals](../../visuals/form-4.md) · [Print the visual guide (PDF)](../../visuals/form-4.pdf)

## Unit 7. Predict what the dispatcher can act on

12 teaching hours · Puerto Rico freight and Dominican Republic logistics

![Puerto Rico and Dominican Republic · freight. Stops are Available freight records, Decision time, Dispatcher review.](../../visuals/art/unit-07.webp)

The clock separates the information staff have at dispatch from later arrival records. A score must use the fields available before the decision.

[Play the 3D GIF](../../visuals/art/unit-07.gif) · [Week 1 diagram](../../visuals/form-4.md#week-1)

**Learning objective.** Define a prediction target, time of prediction and manual baseline.

A prediction target maps a decision to a measurable outcome. If the freight desk wants to call the next customer before a delay, the label might be “arrival more than 20 minutes late.” Specify when the forecast is made and what the desk knows at that moment.

A rule engine uses written rules. A classifier learns a label from examples. A text generator can turn verified results into a brief note. Keep the late-arrival outcome separate from the evidence used to predict it.

**Board demonstration.** A shipment expected at 11:00 arrives at 11:21, so it is late by the proposed “more than 20” definition. An 11:10 arrival is on time under that definition. Ask which fields a dispatcher can know at 10:00.

**Check for understanding.** Students may describe a goal such as “improve shipping” without a measurable target or a decision time.

**Homework.** Describe a timing decision at a market, depot or bus stop. Draw a before-and-after line and put each field on the side where it first becomes available.

[Python notebook](unit-07.ipynb)

## Unit 8. What a river sample can say

16 teaching hours · Belize, Guyana and Suriname water management

![Belize, Guyana and Suriname · river monitoring. Stops are Measure rainfall, Read river and pump logs, Plot matched rows.](../../visuals/art/unit-08.webp)

Compare observations from the same site and period. Rain can affect both river height and pump use, so a pattern in the plot needs an explanation.

[Play the 3D GIF](../../visuals/art/unit-08.gif) · [Week 8 diagram](../../visuals/form-4.md#week-8)

**Learning objective.** Describe sampling and missingness and separate correlation from a causal claim.

An observation needs a unit, period and location. A summary of gauge-days is different from a summary of rivers. Compare data collected over similar periods and make sampling gaps visible before interpreting a chart.

A scatterplot shows paired observations. Correlation describes a pattern in the pairs. A third factor can move both variables. If rain raises both river height and pump use, the plot alone cannot establish whether pump use raises the river.

**Board demonstration.** Compare two periods from the same gauge. If observations stop on flooded days, the sample may understate high water. Mark a blank with a reason where the record provides one.

**Check for understanding.** Collect the denominator with every graph. Exclusions for paired analysis can differ from exclusions for a single variable.

**Homework.** Using the practice table, write two figure captions. One should state what the chart shows. The second should replace an overstrong causal statement with a narrower claim.

[Python notebook](unit-08.ipynb)

## Unit 9. A baseline for inspecting plant leaves

16 teaching hours · Belize produce inspection and Saint Lucia growers

![Belize and Saint Lucia · field inspection. Stops are Record leaf features, Hold out a batch, Score on reserved leaves.](../../visuals/art/unit-09.webp)

Separate whole batches before fitting the leaf rule. Use the same reserved leaves to test the classifier and the majority-label rule.

[Play the 3D GIF](../../visuals/art/unit-09.gif) · [Week 25 diagram](../../visuals/form-4.md#week-25)

**Learning objective.** Train a nearest-mean classifier and evaluate it on a reserved sample beside a baseline.

For a one-feature classifier, find the average feature for each labelled training group. Assign a new row to the closest group average. The boundary is halfway between the averages. This is one classroom method with clear limits on what a single feature can decide.

Hold out the test batch first. Use the same test rows for both methods. The majority-class baseline predicts the most frequent training label for every test row. Examples from one batch should stay together when conditions within a batch are alike.

**Board demonstration.** Use healthy training scores of 2 and 4 and damage scores of 8 and 10. The group averages are 3 and 9. A new score of 7 is closer to 9. Decide the tie rule before the test is opened.

**Check for understanding.** Test evidence should guide a later design decision, with a new reserved set for final reporting.

![Diagram for A baseline for inspecting plant leaves](../../diagrams/train-and-test.png)

**Homework.** Use a supplied dataset or the workbook tab to compare a nearest-mean rule with an always-majority rule. Give a scenario in which a picture may not be safe to classify.

[Python notebook](unit-09.ipynb)
