# Lower sixth · Year plan

36 weeks · 3 hours a week · 108 planned hours

**Choose a model and check what transfers.** Can you trace a model, give a measure of uncertainty and preserve an independent test?

[Lecture notes and notebooks](README.md) · [Student workbook and exam](student-workbook.pdf) · [Term checks](term-checks.md) · [Quizzes](quizzes.md) · [Marking key](marking-key.md)

Use the numbered unit in the form guide for the core explanation. Run the week’s activity with the linked notebook, teacher-prepared examples or paper. The final two weeks of each term give pupils time to use feedback and show what they can do independently.

## Term 1. Search, prediction and neural networks

Draw a trace a classmate can explain.

[Unit 13 notebook](unit-13.ipynb)

| Week and topic | In class | Check the work | Homework |
|---|---|---|---|
| 1. **Place the decision in the workflow** (Unit 13) · [Visual](../../visuals/lower-sixth.md#week-1) | Map a regional ferry problem from passenger request to supervisor decision. Separate a route search from a delay estimate. | Draw inputs, outputs and responsible person. | Name the evidence a route search needs. |
| 2. **Draw the route graph** (Unit 13) · [Visual](../../visuals/lower-sixth.md#week-2) | Use five stops from a practice map, with distances on the edges. Compare the first path found with the least-cost path. | A trace lists explored stops and total path cost. | Add a closed edge and search again. |
| 3. **Classify or cluster** (Unit 13) · [Visual](../../visuals/lower-sixth.md#week-3) | Sort a set of trips with reference delay labels, then group trips without them by observed features. | Explain how training labels change the question. | Name one risk of treating a cluster as a cause. |
| 4. **Read a neuron** (Unit 13) · [Visual](../../visuals/lower-sixth.md#week-4) | Multiply inputs by weights, add the bias and apply ReLU. Run one negative and one positive case. | All three arithmetic steps are visible. | Trace a row with a zero pre-activation value. |
| 5. **Trace the hidden layer** (Unit 13) · [Visual](../../visuals/lower-sixth.md#week-5) | Use the supplied diagram and compute h1 and h2. Explain what each line in the notebook takes as input. | Same result on paper and in Python. | Change the scaled seat count and explain the effect. |
| 6. **Compare score and probability** (Unit 13) · [Visual](../../visuals/lower-sixth.md#week-6) | Compare a raw queue score with labelled outcomes. Describe what would be needed for a probability estimate. | Use units and the right name for the score. | Draw a small reliability table for provided examples. |
| 7. **Pick an operating boundary** (Unit 13) · [Visual](../../visuals/lower-sixth.md#week-7) | Decide which queue scores should go to a supervisor. Trace the equality case with a written rule. | A second learner can recover the same review queue. | Explain what a false referral costs. |
| 8. **Observe where data came from** (Unit 13) · [Visual](../../visuals/lower-sixth.md#week-8) | Add a poor-weather practice batch. Consider whether the first model saw equivalent conditions. | A separate row reports the new condition and error count. | Design a comparison for another port. |
| 9. **Trace a generated message** (Unit 13) · [Visual](../../visuals/lower-sixth.md#week-9) | Draw a separate branch for a source-bound passenger message. Include evidence, missing facts and human review. | No action is assigned to an unverified generated claim. | Write a short response when the departure time is unknown. |
| 10. **Assemble a system sketch** (Unit 13) · [Visual](../../visuals/lower-sixth.md#week-10) | Combine a route graph, numeric prediction and source-based reply with labelled boundaries. | Reviewers can identify a method and its owner at each point. | Correct one misleading arrow or label. |
| 11. **Trace a new hidden layer** (Unit 13) · [Visual](../../visuals/lower-sixth.md#week-11) | Work a new hidden layer on paper after feedback. Compare its output with an executable cell. | A trace states what would change the decision. | Complete the architecture quiz. |
| 12. **Term 1 check** (Unit 13) · [Visual](../../visuals/lower-sixth.md#week-12) | Present a fresh routing and neural-network exercise. Ask where the person takes over and why. | Mark arithmetic, method choice and handoff separately. | Keep a readable system diagram. |

## Term 2. Probability, sample size and uncertainty

Distinguish what the test saw from what the next site may see.

[Unit 14 notebook](unit-14.ipynb)

| Week and topic | In class | Check the work | Homework |
|---|---|---|---|
| 13. **Observe the base rate** (Unit 14) · [Visual](../../visuals/lower-sixth.md#week-13) | Use the Cayman Islands practice counts. Write expected events among all trips before looking at flags. | Correct numerator, denominator and population. | Use a second sample with a lower base rate. |
| 14. **Fill all four cells** (Unit 14) · [Visual](../../visuals/lower-sixth.md#week-14) | Build a confusion matrix from the total event and flag counts. Check cells sum to all trips. | Four checked counts and a written consistency check. | Look for an impossible count. |
| 15. **Switch the condition** (Unit 14) · [Visual](../../visuals/lower-sixth.md#week-15) | Calculate event given flag and flag given event using the same counts. Explain the difference to a harbour officer. | Two correct conditional probabilities with denominators. | Draw the populations as labelled boxes. |
| 16. **Hold recall fixed** (Unit 14) · [Visual](../../visuals/lower-sixth.md#week-16) | Simulate the same recall at a lower base rate. Compare how many flags are true and how many require review. | A row relates the base rate to staff workload. | Find a count that would change the recommendation. |
| 17. **An interval by hand** (Unit 14) · [Visual](../../visuals/lower-sixth.md#week-17) | Use the printed Wilson formula with p, n and z on a four-out-of-five example. | Substitute the values before reporting both bounds. | Find a calculator check for the same result. |
| 18. **Same rate, different evidence** (Unit 14) · [Visual](../../visuals/lower-sixth.md#week-18) | Calculate Wilson limits for four out of five and 40 out of 50. Compare width and sample conditions. | Both intervals and a claim limited to the samples. | Write what wider means to a pilot owner. |
| 19. **Check the spreadsheet** (Unit 14) · [Visual](../../visuals/lower-sixth.md#week-19) | Trace the intermediate terms in the Wilson tab. Try a missing event count and a valid zero-success case. | Record which scenarios produce a valid interval. | Recalculate one example in the notebook. |
| 20. **Repeated trips** (Unit 14) · [Visual](../../visuals/lower-sixth.md#week-20) | Group vessel examples by identifier. Ask which trips share conditions and how this affects evidence. | A sampling plan lists the unit and kept-together groups. | Identify a false claim of independence. |
| 21. **Uncertainty by location** (Unit 14) · [Visual](../../visuals/lower-sixth.md#week-21) | Compare two practice sites with different counts and rates. Preserve the distinct numbers. | A comparison includes groups, intervals and sample notes. | Explain why pooling could hide an issue. |
| 22. **Write a reviewed finding** (Unit 14) · [Visual](../../visuals/lower-sixth.md#week-22) | Give a short evidence note with base rate, precision and the uncertainty around recall. | The conclusion is limited to a justified population. | Ask a partner which phrase implies too much. |
| 23. **Rework a probability and its interval** (Unit 14) · [Visual](../../visuals/lower-sixth.md#week-23) | Correct one conditional probability and one interval result. Try a fresh rare-event example unaided. | Show the revision and a second worked answer. | Complete the Unit 14 quiz. |
| 24. **Term 2 check** (Unit 14) · [Visual](../../visuals/lower-sixth.md#week-24) | Use an unseen marine monitoring exercise with a small group. Ask for a metric, interval and bounded recommendation. | Mark substitution and interpretation separately. | Save a table a peer can reproduce. |

## Term 3. Keep the final test independent

Produce a frozen comparison and an honest weak result.

[Unit 15 notebook](unit-15.ipynb)

| Week and topic | In class | Check the work | Homework |
|---|---|---|---|
| 25. **Name train, validate and test** (Unit 15) · [Visual](../../visuals/lower-sixth.md#week-25) | Label three sample envelopes and decide which can change a model setting. | A dated split sheet explains each data role. | Mark where the final test stays closed. |
| 26. **Prevent leakage** (Unit 15) · [Visual](../../visuals/lower-sixth.md#week-26) | Sort candidate fields into before and after a decision. Group related rows before splitting. | Flag an incident report created after the outcome. | Design a route, vessel or date grouping rule. |
| 27. **Compare candidate thresholds** (Unit 15) · [Visual](../../visuals/lower-sixth.md#week-27) | Calculate validation results at 6 and 8 and apply the stated tie rule. | A reproducible rule chooses the same threshold. | Try a different validation cost preference without using test labels. |
| 28. **Freeze the choice** (Unit 15) · [Visual](../../visuals/lower-sixth.md#week-28) | Record the selected threshold and code version. Ask another pupil to keep the reserve examples. | A signed-off scoring plan and metric definitions. | Describe what action would require a new reserve set. |
| 29. **Open the test once** (Unit 15) · [Visual](../../visuals/lower-sixth.md#week-29) | Score the separate river site. Keep the original threshold and report misses and false alerts. | A held-out report shows its weak score and denominator. | Write the conditions observed at the new site. |
| 30. **Check the shift** (Unit 15) · [Visual](../../visuals/lower-sixth.md#week-30) | Compare features by period and site. Propose a reason for the shift that can be tested. | One feature summary and a follow-up measurement. | Check a unit or sensor change before inferring a cause. |
| 31. **Use grouped validation** (Unit 15) · [Visual](../../visuals/lower-sixth.md#week-31) | Build two folds by route. Explain what crosses between train and validation and what stays together. | A split record a partner can audit. | Repeat the trace with a third route. |
| 32. **Compare with the baseline** (Unit 15) · [Visual](../../visuals/lower-sixth.md#week-32) | Score the manual method on exactly the held-out rows. State which report can be trusted independently. | Both sets of predictions and a shared outcome vector. | Explain why no single row should move between sets afterward. |
| 33. **Design a second site test** (Unit 15) · [Visual](../../visuals/lower-sixth.md#week-33) | Choose a different local river or route with a comparable event label. Register the method before collecting it. | A new test plan names sampling period, owner and limits. | List two conditions a reviewer would check. |
| 34. **Defend reproducibility** (Unit 15) · [Visual](../../visuals/lower-sixth.md#week-34) | Hand another pupil the evaluation files. Ask them to explain one missed event and independently obtain the same score. | Replication and one explanation are marked individually. | Leave a clear instruction if anything is missing. |
| 35. **Final practice paper** (Unit 15) · [Visual](../../visuals/lower-sixth.md#week-35) | Sit the lower sixth paper. Redo one uncertainty or evaluation question with different values. | Compare both answers against the mark scheme. | Choose an upper sixth preparation task. |
| 36. **Year-end handover** (Unit 15) · [Visual](../../visuals/lower-sixth.md#week-36) | Deliver model card, baseline, frozen split, scores and limitations. Give a five-minute defence. | One falsifiable condition for a further trial. | Retain files a future class can verify. |

## Diagrams

![Two inputs pass through a hidden layer to a queue score and human review.](../../diagrams/neural-network.png)

Two inputs pass through a hidden layer to a queue score and human review.

![The count of actual events and the observed recall go into the formula. The result is the centre plus or minus the radius.](../../diagrams/wilson-by-hand.png)

The count of actual events and the observed recall go into the formula. The result is the centre plus or minus the radius.
