# Upper sixth

17–18 years, indicative · 60 core unit hours · CAPE-aligned capstone

Audit fairness, compute toy attention and defend a bounded release decision. Allow local industry projects with public or practice data. Give the hardest comparison or limitation part of the oral defence.

[36-week plan](YEAR-PLAN.md) · [Student workbook and practice exam (PDF)](student-workbook.pdf) · [Quizzes](quizzes.md) · [Teacher marking key](marking-key.md)

Curriculum developed by Adrian Dunkley. The figures, model replies and exercises are classroom practice data. Use the teacher's approved sources for real services or decisions.

[Weekly lesson visuals](../../visuals/upper-sixth.md) · [Print the visual guide (PDF)](../../visuals/upper-sixth.pdf)

## Unit 16. Who can appeal an automated decision?

18 teaching hours · Trinidad and Tobago energy service and Panama service desks

![Trinidad and Tobago and Panama · service desks. Stops are Read a service decision, Compare group outcomes, Send an appeal for review.](../../visuals/art/unit-16.webp)

The customer receives a decision. Check who bears the errors and trace how staff can correct a decision after an appeal.

[Play the 3D GIF](../../visuals/art/unit-16.gif) · [Week 1 diagram](../../visuals/upper-sixth.md#week-1)

**Learning objective.** Compare subgroup rates, assign accountability and design a review and appeals process.

A fairness audit separates who is represented, who is flagged and who receives help. Match the metric to the decision. Equal flagging can occur alongside unequal recall. Gather language and access labels through school-approved methods and only when the question needs them.

A risk register gives a named owner, trigger, action and review date. A useful appeal process lets a person see the reason, ask for a human check and submit corrected information. Assign authority to the reviewer.

**Board demonstration.** Prepare two groups with equal selection rates and different event counts. Ask pupils why selection alone could miss a problem. Keep the raw counts next to the three rates.

**Check for understanding.** Identical percentage labels do not make groups comparable. Review definitions, sample sizes and handling routes.

**Homework.** Compare a staffing rule and a threshold change. Write who gains, who waits, who can appeal and what new evidence would change your recommendation.

[Python notebook](unit-16.ipynb)

## Unit 17. From tokens to a verified answer

18 teaching hours · Aruba and Bonaire guest information, regional bilingual services

![Aruba and Bonaire · guest information. Stops are Split the text into tokens, Weight values with attention, Verify the answer.](../../visuals/art/unit-17.webp)

The token blocks feed a model layer. Follow the output to the dated notice to check a generated claim before it reaches a visitor.

[Play the 3D GIF](../../visuals/art/unit-17.gif) · [Week 13 diagram](../../visuals/upper-sixth.md#week-13)

**Learning objective.** Trace simplified attention and test an assistant against a small fixed bilingual evidence pack.

A transformer computes attention weights from relationships between token representations. Keys are matched to a query. Normalised scores weight the values. The worked exercise uses one query and two keys to teach the weighted sum. Full models use learned representations, scaling and multiple layers.

A prompt states the job, includes approved evidence and specifies the response and referral format. Test unsupported answers separately from wrong supported facts. An architecture lesson cannot certify a model's answer, so design a source-based test alongside it.

**Board demonstration.** Use attention scores [0, 0]. Softmax gives [0.5, 0.5]. If the two scalar values are 2 and 8, the weighted sum is 5. In a separate notice check, mark “not in source” before prompting the assistant.

**Check for understanding.** Attention weights on toy inputs explain the calculation. They do not by themselves explain a full system decision.

![Diagram for From tokens to a verified answer](../../diagrams/attention.png)

**Homework.** Build a tiny test set for a school-approved bulletin. Keep the original and each approved translation, list the required facts and explain one case where the assistant should defer.

[Python notebook](unit-17.ipynb)

## Unit 18. Make the case for a limited pilot

24 teaching hours · Regional logistics across Colombia, Jamaica and Saint Martin

![Colombia, Jamaica and Saint Martin · trial review. Stops are Prepare the trial record, Compare sites and errors, Rehearse the fallback.](../../visuals/art/unit-18.webp)

Keep the baseline and model results side by side. The switch represents the agreement to fall back to the manual process if the trial crosses its stop condition.

[Play the 3D GIF](../../visuals/art/unit-18.gif) · [Week 25 diagram](../../visuals/upper-sixth.md#week-25)

**Learning objective.** Defend a reproducible capstone with a baseline, fairness tests, an owner and stop criteria.

Write the capstone for the person who can approve a trial. Give them a short decision record, a report and the files needed to reproduce the comparison. Record the data source, method, intended use, excluded uses and unresolved errors.

A model card describes intended use and limits. A risk register describes who checks problems and when. A pilot needs monitoring, an alternative workflow and an agreed condition for stopping. Preserve the baseline even when a prototype appears to improve a score.

**Board demonstration.** Compare two independent sites with the same metric. Show a case where a pooled average improves but one site's misses rise. Ask the class to name the person who can pause the pilot.

**Check for understanding.** A capstone slide deck is not a replication record. Ask another pupil to run the saved method on an untouched example.

**Homework.** Prepare a five-minute defence. Show your weakest result first, then present the exact finding that would make you stop the proposed pilot.

[Python notebook](unit-18.ipynb)
