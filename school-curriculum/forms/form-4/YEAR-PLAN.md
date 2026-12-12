# Form 4 · Year plan

36 weeks · 3 hours a week · 108 planned hours

**Build a classifier and keep the test independent.** Can you show what the model knew at decision time and compare it fairly with a simple baseline?

[Lecture notes and notebooks](README.md) · [Student workbook and exam](student-workbook.pdf) · [Term checks](term-checks.md) · [Quizzes](quizzes.md) · [Marking key](marking-key.md)

Use the numbered unit in the form guide for the core explanation. Run the week’s activity with the linked notebook, teacher-prepared examples or paper. The final two weeks of each term give pupils time to use feedback and show what they can do independently.

## Term 1. Frame a measurable decision

Freeze a data dictionary and a manual baseline.

[Unit 7 notebook](unit-07.ipynb) · [Unit 8 notebook](unit-08.ipynb)

| Week and topic | In class | Check the work | Homework |
|---|---|---|---|
| 1. **Draw the decision** (Unit 7) · [Visual](../../visuals/form-4.md#week-1) | Map Puerto Rico freight arrivals before and after the 09:00 call. Name the dispatcher and the evidence they can see. | A labelled timeline separates available data and outcomes. | Draw the equivalent timeline for a nearby depot. |
| 2. **Define late** (Unit 7) · [Visual](../../visuals/form-4.md#week-2) | Label delays at 12, 20 and 25 minutes under the stated rule. Compare greater-than and at-least boundaries. | Three labels and an explanation of the threshold. | Give a new value exactly on the boundary. |
| 3. **Choose features at 09:00** (Unit 7) · [Visual](../../visuals/form-4.md#week-3) | Cross out actual arrival and signed receipt. Explain why each would give a misleading result. | A data dictionary marks when each field arrives. | Find a later field in a different sample table. |
| 4. **Write the baseline** (Unit 7) · [Visual](../../visuals/form-4.md#week-4) | Turn a queue-count check into a manual rule. Compare the written criterion with what staff can apply. | Three traceable manual decisions. | Test the rule at two neighbouring queue counts. |
| 5. **Rules, models and generators** (Unit 7) · [Visual](../../visuals/form-4.md#week-5) | Compare a rule engine, classifier and generated passenger message. Use one dispatch case to separate their jobs. | Assign one purpose and one limit to each approach. | Give an example of a verified status message. |
| 6. **Trace a label in Python** (Unit 7) · [Visual](../../visuals/form-4.md#week-6) | Change the label rule in a new notebook cell. Print labels for 19, 20 and 21 minutes. | The code boundary agrees with the written target. | Trace the same labels by hand. |
| 7. **Who owns the call?** (Unit 7) · [Visual](../../visuals/form-4.md#week-7) | Read a false-delay example and decide who confirms it. Budget how many checks fit before sailing. | A fault-handling line names the owner and deadline. | Write a message that sends an uncertain result to a person. |
| 8. **What is a row?** (Unit 8) · [Visual](../../visuals/form-4.md#week-8) | Compare trips, boats and days in two local files. Pick a unit of analysis and time window. | A short metadata sheet states the population and unit. | Count rows from two different units without pooling them. |
| 9. **Draw a sampling plan** (Unit 8) · [Visual](../../visuals/form-4.md#week-9) | Choose comparable trips from two depots. Leave a late shift out deliberately and ask what claim survives. | A sampling plan labels the unobserved shift. | List two ways to reach the missing group. |
| 10. **Practice evidence pack** (Unit 7) · [Visual](../../visuals/form-4.md#week-10) | Combine the target, three available fields, manual baseline and five practice labels. | A peer reproduces one prediction before reading your results. | Correct the first ambiguous definition. |
| 11. **Feedback and fresh trace** (Unit 7) · [Visual](../../visuals/form-4.md#week-11) | Read feedback on one boundary or leakage item. Trace a new rule on the same-sized table. | Show why the error no longer occurs. | Repeat the step away from the original worked example. |
| 12. **Term 1 check** (Unit 7) · [Visual](../../visuals/form-4.md#week-12) | Give an unseen dispatch record and ask for labels, leakage and a baseline with an owner. | Mark the three skills independently. | Save a corrected data dictionary for next term. |

## Term 2. Sample, summarise and question the result

Prepare a graph that explains what was observed.

[Unit 8 notebook](unit-08.ipynb)

| Week and topic | In class | Check the work | Homework |
|---|---|---|---|
| 13. **Rain and river height** (Unit 8) · [Visual](../../visuals/form-4.md#week-13) | Use Belize, Guyana or Suriname practice pairs. Write mm and cm on separate columns. | Table has units and a location for every recorded pair. | Check that a reading is tied to the correct day. |
| 14. **Mark missingness** (Unit 8) · [Visual](../../visuals/form-4.md#week-14) | Find values usable in the height-only summary and those usable in a scatterplot. | Two denominators with the reason for each difference. | Draw a missingness tally by location. |
| 15. **Median and spread** (Unit 8) · [Visual](../../visuals/form-4.md#week-15) | Calculate medians by place and compare a range or interquartile range. Flag an unusual value for review. | A result table states method and sufficient working. | Explain what a wider range can and cannot establish. |
| 16. **Make a scatterplot** (Unit 8) · [Visual](../../visuals/form-4.md#week-16) | Plot complete pairs in two groups. Label axes and distinguish identical x values from different sites. | A peer can identify group, unit and counts unaided. | Annotate the missing row beneath the graph. |
| 17. **Rain and pump hours** (Unit 8) · [Visual](../../visuals/form-4.md#week-17) | Sketch how rain may change river height and pump use. Mark what the scatterplot observes. | One alternative explanation beside the claimed relationship. | Write a second factor that would need measurement. |
| 18. **Match a time window** (Unit 8) · [Visual](../../visuals/form-4.md#week-18) | Compare two weeks with different weather. Match the dates or explain the mismatch before comparing averages. | A dated plan makes the intended comparison fairer. | Find a row recorded outside the chosen window. |
| 19. **Read a CSV in Python** (Unit 8) · [Visual](../../visuals/form-4.md#week-19) | Use the paired records notebook. Filter absent values without removing observed zeros. | Run the same filter for a height-only and paired summary. | Explain why the lists have different lengths. |
| 20. **Choose a defensible chart** (Unit 8) · [Visual](../../visuals/form-4.md#week-20) | Compare a count chart with a scatterplot for this question. Identify the caption each can support. | A method note explains the chosen plot. | Improve axis labels so a new reader can reproduce it. |
| 21. **Check a new context** (Unit 8) · [Visual](../../visuals/form-4.md#week-21) | Try a rainfall and water-level sample from Guatemala or Chile. State how definitions differ. | Keep comparable units or show a documented conversion. | Name one population that should stay separate. |
| 22. **Write the result** (Unit 8) · [Visual](../../visuals/form-4.md#week-22) | Give a site manager a graph, one supported sentence and one measurement to collect next. | The recommendation follows from the counts and observed period. | Ask a peer which word implies causation. |
| 23. **Feedback and repeat** (Unit 8) · [Visual](../../visuals/form-4.md#week-23) | Apply marking feedback to a graph, then make a new one with a different blank entry. | The new graph marks the correct population and denominator. | Save a clean version and the initial version. |
| 24. **Term 2 check** (Unit 8) · [Visual](../../visuals/form-4.md#week-24) | Use an unseen set of paired measurements. Assess complete pairs, median and a caption with a limitation. | Collect an individual plot and a defensible follow-up. | Carry the data quality checklist into model testing. |

## Term 3. Train, compare and defend a first model

Show the model and baseline on the same reserved cases.

[Unit 9 notebook](unit-09.ipynb)

| Week and topic | In class | Check the work | Homework |
|---|---|---|---|
| 25. **Inspect the leaf case** (Unit 9) · [Visual](../../visuals/form-4.md#week-25) | Identify the spots feature and reference labels in Belize practice examples. Sort growing batches. | A labelled table distinguishes score, predicted class and actual class. | Write a two-sentence description for another pupil. |
| 26. **Make a clean split** (Unit 9) · [Visual](../../visuals/form-4.md#week-26) | Reserve whole batches before fitting. Ask someone else to store the test labels. | A dated split names train and reserve batches. | Explain why a second photo of one leaf stays in its batch. |
| 27. **Compute group means** (Unit 9) · [Visual](../../visuals/form-4.md#week-27) | Use a worksheet and calculator to find healthy and damaged averages from training only. | Show both denominators and averages. | Try a small example using four training rows. |
| 28. **Trace a boundary** (Unit 9) · [Visual](../../visuals/form-4.md#week-28) | Use nearest mean and the agreed tie rule. Test numbers just either side of the midpoint. | A hand trace agrees with the rule at equality. | Write the decision for an exact midpoint. |
| 29. **Run the notebook** (Unit 9) · [Visual](../../visuals/form-4.md#week-29) | Fit centres from the training records and run both classifiers on the held-out examples. | Save predictions, expected labels and correct counts. | Change a copy of training data and explain the change. |
| 30. **Compare a baseline** (Unit 9) · [Visual](../../visuals/form-4.md#week-30) | Predict the most frequent training label on every reserved row. Compare against nearest mean. | Both scores use the identical denominator. | Write one reason to keep the simpler method. |
| 31. **Find an error by condition** (Unit 9) · [Visual](../../visuals/form-4.md#week-31) | Test a fresh shaded batch. Keep the original split and model version clear in the report. | One error analysis states source, group and what happened. | Name a possible cause to test next. |
| 32. **Transfer to another farm** (Unit 9) · [Visual](../../visuals/form-4.md#week-32) | Use the Saint Lucia or Chile case to design a matching test. Keep units and label rules aligned. | A second test plan includes both classes and the baseline. | Ask how two reviewers would label ambiguous leaves. |
| 33. **Prepare a short report** (Unit 9) · [Visual](../../visuals/form-4.md#week-33) | Order decision, samples, method, comparison and limits in one reproducible file. | A peer can rerun the comparison on the saved table. | Add a note explaining the tie rule. |
| 34. **Independent practical** (Unit 9) · [Visual](../../visuals/form-4.md#week-34) | Classify fresh rows and explain a case on which the classifier should refer to a person. | Mark reasons and calculations separately. | Write one justified condition for another trial. |
| 35. **Final practice paper** (Unit 9) · [Visual](../../visuals/form-4.md#week-35) | Use the Form 4 paper. Rework a test-split or boundary question on a fresh example. | Save one corrected item and show what changed. | Prepare a short bridge note for Form 5. |
| 36. **Year-end handover** (Unit 9) · [Visual](../../visuals/form-4.md#week-36) | Give another pupil the data dictionary, code or sheet and test rows. | They reproduce one result without seeing your answer. | Make the missing-condition note visible in your handover. |

## Diagrams

![Group the rows before splitting. Fit on training data. Score both methods on the same reserve rows.](../../diagrams/train-and-test.png)

Group the rows before splitting. Fit on training data. Score both methods on the same reserve rows.
