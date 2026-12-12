# Form 2

12–13 years, indicative · 15 core unit hours · CCSLC foundations

Trace a sensor rule, test the result and write a source-bound prompt. Use one week on new test examples and one on noticing what changes when a source is missing.

[36-week plan](YEAR-PLAN.md) · [Student workbook and practice exam (PDF)](student-workbook.pdf) · [Quizzes](quizzes.md) · [Teacher marking key](marking-key.md)

Curriculum developed by Adrian Dunkley. The figures, model replies and exercises are classroom practice data. Use the teacher's approved sources for real services or decisions.

[Weekly lesson visuals](../../visuals/form-2.md) · [Print the visual guide (PDF)](../../visuals/form-2.pdf)

## Unit 3. A camera reads fruit under two lights

8 teaching hours · Trinidad and Tobago food packing

![Trinidad and Tobago · fruit packing. Stops are Keep the fruit fixed, Change the light, Compare flags.](../../visuals/art/unit-03.webp)

Follow the fruit from the crate past the camera to the sorting tray. Changing the light can change the reading while the fruit stays the same.

[Play the 3D GIF](../../visuals/art/unit-03.gif) · [Week 1 diagram](../../visuals/form-2.md#week-1)

**Learning objective.** Write a threshold rule, separate training and testing, and explain how light changes a recorded input.

A camera records light as numbers. A simplified brightness score is one feature. A system can mistake shade for a change in the product when its examples cover only a bright packing room.

A label records what the example should be called. Keep new examples aside until after setting a rule or training a model. If a pupil changes the threshold after looking at the test, collect fresh examples to judge the new choice.

**Board demonstration.** Put six labelled cards into a training envelope. Use four unseen cards as test fruit. Estimate a brightness threshold from the first envelope before opening the second.

**Check for understanding.** A label is the reference answer. Keep predicted class and reference label in different columns.

**Homework.** Make four paper examples of a simple classification task. Define an observable feature. Ask a classmate how changing light, angle or background could change the observed feature.

[Python notebook](unit-03.ipynb)

## Unit 4. Can the hotel publish this answer?

7 teaching hours · Jamaica hospitality and guest notices

![Jamaica · hotel notice desk. Stops are Read the dated notice, Check the reply, Verify or refer.](../../visuals/art/unit-04.webp)

Start at the noticeboard. Bring the draft to the desk and check its details against the source before a member of staff shares it.

[Play the 3D GIF](../../visuals/art/unit-04.gif) · [Week 13 diagram](../../visuals/form-2.md#week-13)

**Learning objective.** Write a prompt that tells AI which notice to use. Correct a generated claim against that notice.

A generative system produces text from learned patterns and the supplied context. A fluent sentence can introduce an unsupported time, place or phone number. Tell the system exactly which notice to use. Give it words to use if a fact is missing.

Name the job, set the boundary, prescribe the output and decide how to verify it. For this activity use a teacher-prepared answer. Ask a pupil to underline the exact notice sentence supporting each claim.

**Board demonstration.** Notice: “Breakfast starts at 07:00. Ask reception about dietary options.” Ask for a two-line summary using only the notice and an “ask reception” response when the fact is absent. Show why adding a menu would need a separate source.

**Check for understanding.** Pupils may treat a generated citation as proof. Ask them to open or locate the evidence itself.

![Diagram for Can the hotel publish this answer?](../../diagrams/check-the-notice.png)

**Homework.** Find a public schedule or use J17. Write a fresh prompt, annotate two claims against the source and mark one question the source cannot answer. Keep the source date.

[Python notebook](unit-04.ipynb)
