# Beyond CAPE

18+ years, indicative · 12 core unit hours · Optional extension

Run a vessel-level uncertainty check and write an operating agreement. Use this as bridging study before university or technical training. Review algebra, probability and Python first.

[36-week plan](YEAR-PLAN.md) · [Student workbook and practice exam (PDF)](student-workbook.pdf) · [Quizzes](quizzes.md) · [Teacher marking key](marking-key.md)

Curriculum developed by Adrian Dunkley. The figures, model replies and exercises are classroom practice data. Use the teacher's approved sources for real services or decisions.

[Weekly lesson visuals](../../visuals/beyond-cape.md) · [Print the visual guide (PDF)](../../visuals/beyond-cape.pdf)

## Unit 19. Review repeat trips after the pilot changes

12 teaching hours · Bahamas and Barbados inter-island logistics practice

![Bahamas and Barbados · repeat ferry trips. Stops are Group trips by vessel, Check weekly counts, Follow the review rule.](../../visuals/art/unit-19.webp)

Repeated trips from the same vessel travel together in the resample. Check the weekly denominator before deciding whether the review rule has been met.

[Play the 3D GIF](../../visuals/art/unit-19.gif) · [Week 1 diagram](../../visuals/beyond-cape.md#week-1)

**Learning objective.** Run a grouped bootstrap sensitivity check and specify a monitoring agreement beyond CAPE.

A bootstrap samples observed groups with replacement. When one vessel makes several related trips, draw whole vessels, keeping their trips together. An interval based on four vessels remains limited by the sample and can miss a new fleet or season.

A monitoring agreement names a metric, denominator, owner, schedule and action. It also records the costs of delay and human checks. Write the stop rule before seeing the next batch.

**Board demonstration.** Container desk A has two vessels with four trips each. Draw one vessel twice and another zero times. Recalculate recall using all trips in the resulting groups and explain why the rows should travel together.

**Check for understanding.** Resampling similar trips row by row can overstate certainty. A bootstrap also cannot manufacture evidence about a missing route.

![Diagram for Review repeat trips after the pilot changes](../../diagrams/monitor-two-weeks.png)

**Homework.** Write a one-page monitoring agreement. Include a minimum group count, incident referral, a data retention decision and the exact action if the limit is crossed.

[Python notebook](unit-19.ipynb)
