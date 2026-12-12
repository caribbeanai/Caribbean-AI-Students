# Lower sixth

16–17 years, indicative · 60 core unit hours · CAPE-aligned study

Trace a neural network, quantify uncertainty and evaluate on a reserved group. Use a small coding bridge if students arrive from another pathway. Include a written explanation of uncertainty alongside code output.

[36-week plan](YEAR-PLAN.md) · [Student workbook and practice exam (PDF)](student-workbook.pdf) · [Quizzes](quizzes.md) · [Teacher marking key](marking-key.md)

Curriculum developed by Adrian Dunkley. The figures, model replies and exercises are classroom practice data. Use the teacher's approved sources for real services or decisions.

[Weekly lesson visuals](../../visuals/lower-sixth.md) · [Print the visual guide (PDF)](../../visuals/lower-sixth.pdf)

## Unit 13. Trace a model from a question to an action

16 teaching hours · Turks and Caicos visitor access and regional ferry routing

![Turks and Caicos · visitor routing. Stops are Draw the journey links, Trace the model score, Hand off the decision.](../../visuals/art/unit-13.webp)

The route links show how stops connect. Follow data into the model, then follow its score to the person who reviews the route choice.

[Play the 3D GIF](../../visuals/art/unit-13.gif) · [Week 1 diagram](../../visuals/lower-sixth.md#week-1)

**Learning objective.** Compare routing, prediction, grouping and generation, then trace a small neural network.

A search algorithm explores possible actions. A supervised classifier learns from labelled examples. Clustering groups examples by similarity without given class labels. A generative model produces new output. A ferry operator might use different methods for a route, a demand forecast and a passenger message.

A neuron multiplies inputs by weights, adds a bias and applies an activation. Rectified linear activation returns zero below zero. Many connected layers can learn intermediate features. A classroom forward pass shows arithmetic on fixed weights. Training would adjust weights from examples.

**Board demonstration.** Use x=(2, 1), h₁=max(0, x₁ − x₂), h₂=max(0, x₁ + x₂ − 1), output score 2h₁ + h₂. Change x₂ and ask who checks the resulting queue action.

**Check for understanding.** A score is not automatically a probability. Ask whether it has been calibrated before describing it as a chance.

![Diagram for Trace a model from a question to an action](../../diagrams/neural-network.png)

**Homework.** Draw the supplied network with one added input. Annotate the data needed to estimate a weight and identify a point where a person can override the result.

[Python notebook](unit-13.ipynb)

## Unit 14. Use a base rate before trusting an alert

22 teaching hours · Cayman Islands marine monitoring practice

![Cayman Islands · marine alerts. Stops are Count observed events, Cross alerts with events, Explain a rate.](../../visuals/art/unit-14.webp)

A buoy can send a score to an alert rule. Count actual events and issued alerts separately to see why precision and recall can differ.

[Play the 3D GIF](../../visuals/art/unit-14.gif) · [Week 13 diagram](../../visuals/lower-sixth.md#week-13)

**Learning objective.** Calculate conditional probabilities, build a Wilson interval and explain what small subgroups imply.

The base rate is how often an event occurs in the population at the point of decision. An alert can be sensitive and still raise many false alarms when the event is rare. Write the counts before switching between probability given an event and probability given an alert.

A confidence interval gives a range under a sampling method. The class uses the Wilson score interval for a binomial proportion. For a small set, report the count and interval. A poll of similar boats from one marina gives weaker evidence about different marinas.

**Board demonstration.** Among 100 trips, 10 contain an event. A detector catches 8 and falsely flags 9 normal trips. Recall is 8/10; probability of event given a flag is 8/17. Write out the four cell counts before finding either.

**Check for understanding.** Keep the conditional event on the correct side of “given”. Do not round intermediate values before computing the interval.

![Diagram for Use a base rate before trusting an alert](../../diagrams/wilson-by-hand.png)

**Homework.** Compare the Wilson intervals for 4/5 and 40/50. Explain to a harbour officer why equal estimates can justify different confidence in the result.

[Python notebook](unit-14.ipynb)

## Unit 15. Freeze the test before choosing a model

22 teaching hours · Guyana and French Guiana river transport

![Guyana and French Guiana · river transport. Stops are Group trips by vessel, Choose on validation, Open the test once.](../../visuals/art/unit-15.webp)

The coloured trays keep related trips together. Choose the rule using validation results while the test tray stays closed.

[Play the 3D GIF](../../visuals/art/unit-15.gif) · [Week 25 diagram](../../visuals/lower-sixth.md#week-25)

**Learning objective.** Use validation to choose a threshold, evaluate once on a separate site and flag data leakage.

Use training data to fit parameters. Validation data guide model or threshold choices. The final test estimates performance after decisions are fixed. A report can show both places separately if a new site has a different feature distribution.

Before splitting, decide whether to group by route, season, vessel or person. Features such as a later incident report can leak the target even if the split itself is clean.

**Board demonstration.** Try thresholds 5 and 8 on a validation list. Pick the threshold by a pre-written rule, then reveal the test list. Keep the original allow-or-refer decision for every test row.

**Check for understanding.** Review weak test results as new evidence. Repeated tuning on the final site destroys its independent role.

**Homework.** Write a one-page evaluation protocol with dataset version, split rule, threshold choice, baseline, reporter and conclusion trigger.

[Python notebook](unit-15.ipynb)
