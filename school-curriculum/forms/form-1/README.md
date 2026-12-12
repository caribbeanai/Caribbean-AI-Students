# Form 1

11–12 years, indicative · 13 core unit hours · CCSLC foundations

Classify a rule, research an AI milestone and read a small table. One 50-minute class exercise each week. Show dates and units before students make a claim.

[36-week plan](YEAR-PLAN.md) · [Student workbook and practice exam (PDF)](student-workbook.pdf) · [Quizzes](quizzes.md) · [Teacher marking key](marking-key.md)

Curriculum developed by Adrian Dunkley. The figures, model replies and exercises are classroom practice data. Use the teacher's approved sources for real services or decisions.

[Weekly lesson visuals](../../visuals/form-1.md) · [Print the visual guide (PDF)](../../visuals/form-1.pdf)

## Unit 1. When a port timetable becomes a prediction

5 teaching hours · Bahamas port operations

![Bahamas · ferry dock. Stops are Ferry trip, Time records, Delay estimate.](../../visuals/art/unit-01.webp)

Find the ferry, the pile of trip records and the dispatcher’s desk. Earlier delays can shape the estimate for the next trip. The printed timetable stays fixed.

[Play the 3D GIF](../../visuals/art/unit-01.gif) · [Week 1 diagram](../../visuals/form-1.md#week-1)

**Learning objective.** Distinguish a fixed rule, an expert system and a prediction learned from examples.

A timetable posts a departure time from rules written by a person. A rule-based expert system uses a knowledge base and applies rules to reach a conclusion. A learned model adjusts to examples. A departure estimate that uses labelled delay records is a different claim from the printed timetable.

Read short extracts from Turing’s paper (1950) and the Dartmouth proposal (1955). Put them on a dated timeline with the start of the MYCIN expert-system project (1972) and the publication of the transformer paper (2017). The milestones show different approaches that continue to overlap.

**Board demonstration.** Draw three cards: fixed 10:00 departure, expert advice from stored weather rules, and delay predicted from past voyages. Ask the class to trace which inputs would change each result.

**Check for understanding.** Students may call anything digital AI. Ask them to point to its rule base or training examples.

**Homework.** Draw a six-box map of a familiar port, bus or school process. Label one fixed rule and one prediction that could use recorded outcomes. Keep names and addresses out of the diagram.

[Python notebook](unit-01.ipynb)

## Unit 2. Rain records that leave out a hillside

8 teaching hours · Dominica agricultural field records

![Dominica · hillside rain gauge. Stops are Measure rain, Record a value, Plot the rows.](../../visuals/art/unit-02.webp)

The gauge feeds a record sheet and the measured rows feed the plot. A blank row leaves a gap. A measured zero belongs on the plot.

[Play the 3D GIF](../../visuals/art/unit-02.gif) · [Week 13 diagram](../../visuals/form-1.md#week-13)

**Learning objective.** Compute a mean and median, plot observed readings and report what the sample misses.

A blank rain gauge entry means the amount is unknown. Zero means someone made a reading and observed no rain. Count the values used in the calculation and show how many records were missing.

The mean adds the readings and divides by the number measured. For 0, 2 and a blank, divide 2 by 2. The zero counts. Leave the blank out. The median is the middle after sorting. For an even count, average the two middle readings. An unusually wet day can move the mean more than the median. A coastal sample gives little evidence about a hillside.

**Board demonstration.** Use 2, 4, 6, 8 and 25 mm. The mean is 9 mm and the median is 6 mm. Remove 25 only to illustrate its influence. Ask whether there is evidence of a recording error before dropping it from a real analysis.

**Check for understanding.** Correct calculations can still support a weak claim. Mark the chart and its population separately.

![Diagram for Rain records that leave out a hillside](../../diagrams/read-the-gauge.png)

**Homework.** Draw a seven-day table for an approved weather source or the class practice readings. Label the location and measurement units, and mark gaps with a reason where one is known.

[Python notebook](unit-02.ipynb)
