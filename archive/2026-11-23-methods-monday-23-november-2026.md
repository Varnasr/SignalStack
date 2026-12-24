---
title: "Methods Monday | 23 November 2026"
date: 2026-11-23
type: methods monday
url: https://varna.substack.com/p/methods-monday-23-november-2026
subtitle: "How a survey question's format shapes the answer, what missing-data assumptions require, and how Nepal's census was judged on accuracy, relevance and timeliness."
source: varna.substack.com, fetched by scripts/sync_substack.py
---

# Methods Monday | 23 November 2026

*2026-11-23. Published at [https://varna.substack.com/p/methods-monday-23-november-2026](https://varna.substack.com/p/methods-monday-23-november-2026). This file is a generated copy; the Substack post is the original.*

[![Research Rundown cover for: Methods Monday | 23 November 2026](https://substackcdn.com/image/fetch/$s_!4t8w!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fbea69745-1eef-4c8c-921e-505db03fc0e1_1920x1080.png)](https://substackcdn.com/image/fetch/$s_!4t8w!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fbea69745-1eef-4c8c-921e-505db03fc0e1_1920x1080.png)
*Cover for Methods Monday | 23 November 2026. Illustration made with Canva.*

Research Rundown Methods Monday - 23 November, 2026

A survey can record every answer exactly as given and still misstate what people think. The format of the question can change the answer, the pattern of missing responses can bias an estimate even after careful adjustment, and a census can be run on schedule while the people who need its figures wait for them. These three problems come from different parts of the research process, and each can be checked before data are used.

This week's three papers deal with them in turn. A Norwegian survey experiment compares open-ended and closed questions on the same topic. A statistics preprint sets out what the missing-at-random assumption actually requires. A paper on Nepal's census asks how a national statistical system should judge its own quality. India's own census began its counting phase on 16 November, which gives the last of the three a practical connection.

## Question format, missing data and the quality of a census

### 1. A closed question gave 65.6 per cent support where open answers showed a more divided picture.

Gisle Andersen, Christine Merk and Åsta Dyrnes Nordø study how the format of a survey question shapes the measurement of public attitudes to carbon capture and storage in Norway. Their paper appears in volume 141 of Energy Research and Social Science, under an open licence, and was published online on 15 October 2026.

The design is straightforward. Respondents read a short text and an illustration about a Norwegian carbon capture project. They were first asked to write down what they thought about the project, and then asked a closed question on whether they felt mainly positive, mainly negative, or had no opinion about the technology. The sample was 3,068 respondents, of whom 2,652 wrote an answer to the open question. Because every respondent answered both formats, the two can be compared person by person.

The two formats gave different results. In the closed question, 65.6 per cent chose positive and 10.7 per cent chose negative. In the open answers, which the authors coded into categories, 26.2 per cent were positive, 29.9 per cent were conditionally positive, 12.7 per cent were uncertain and 13.7 per cent were negative. The conditionally positive group is the key to the gap. Of respondents whose open answer was conditionally positive, 85 per cent chose positive in the closed question, which is consistent with a closed format that has no place to record the conditions.

Non-response also differed. In the closed question, 23.3 per cent chose no opinion, against 3.9 per cent in the open answers, and more than half of those who chose no opinion in the closed question gave an evaluation when they wrote in their own words. At the same time, 13.6 per cent left the open question unanswered, against 0.4 per cent for the closed one. The open format recovered views from people who had no ready category, and lost others who did not want to write.

The authors report that the open answers were also socially patterned. Respondents with more familiarity, more education and a younger age were more likely to elaborate, and those answering on mobile devices wrote 42 per cent fewer words.

The study has limits that the authors state. The data were collected in Norway in 2020, where carbon capture has been publicly debated for years, so the levels of support should not be read as current or as applicable elsewhere. The open question always came before the closed one, so format differences cannot be fully separated from order effects. The closed item offered only three options, and the two questions referred to "this project" and "this technology" respectively.

For Indian household and opinion surveys, the practical point is how often a yes, no or don't know item is used for questions where answers depend on conditions. A question such as whether a respondent is satisfied with the public distribution system is a plausible example, and the Norwegian results suggest that the share answering yes could be much larger than the share holding an unconditional view. That application is my inference and not a finding of the paper. I would recommend this paper to researchers drafting attitude and satisfaction modules, and to anyone who reports a single closed-question percentage as public opinion.

Andersen, Gisle, Christine Merk and Åsta Dyrnes Nordø. 2026. "It depends on the question: How survey format shapes the measurement of public attitudes to carbon capture and storage in Norway." Energy Research & Social Science 141, article 105032. Published online 15 October 2026. [Read the open-access paper](https://www.sciencedirect.com/science/article/pii/S2214629626005037).

### 2. The missing-at-random assumption has to be justified by a story about how the data went missing, and adding more variables can break it.

Maya Mathur, Willi Zhang, Shaun Seaman, Rohit Bhattacharya and Ilya Shpitser posted a preprint on arXiv on 17 November 2026, filed under methodology in statistics. A preprint has not been through peer review, and this item draws on its abstract, since the proofs need a specialist reading.

The assumption they examine is called missingness at random, or MAR. It says that, once the variables that were observed are taken into account, whether a value is missing does not depend on the missing value itself. A simple example is a household survey in which income is missing more often for respondents with less education. If education is recorded for everyone and the extra missing income depends only on education, then the data are missing at random given education. Many standard methods, including multiple imputation, rely on this assumption, and it cannot be tested from the observed data alone.

The authors argue that MAR is usually stated as an abstract statistical independence, while researchers reason about causes: why a person skipped a question, dropped out of a panel or could not be reached. They show how to express MAR in terms of paths in a causal diagram, modified so that some causal links stop operating when a variable is missing. Under a condition called faithfulness, MAR holds if and only if the modified diagram contains no path that violates it. The practical consequence, in their words, is that the burden shifts from invoking MAR to justifying on substantive grounds the specific mechanisms it requires.

The second result concerns auxiliary variables, which are complete variables added to an imputation or adjustment model to help recover the missing values. The usual advice is to include as many as are available. The authors show that this can fail. If any set of auxiliary variables makes the data satisfy MAR, then the complete candidates that are ancestors of the target variables or of their missingness indicators are sufficient, and including other candidates can introduce MAR violations that would not otherwise occur.

They illustrate the point with simulations and with data from the Stockholm Public Health Cohort, analysing change in sexual identity. In that example their results indicated that income, a complete candidate auxiliary, should be left out, and including it moved the estimates towards zero.

The abstract does not report limitations. My own reading is that the guidance is only as good as the causal diagram a researcher draws, and the data cannot confirm that diagram. The recommendation is nonetheless useful for survey statisticians who build nonresponse and imputation models for panel surveys, household surveys and large administrative linkages. I would recommend the paper to anyone who adds every available covariate to a weighting or imputation model by habit, and who is willing to write down a reason for each variable.

Mathur, Maya B., Willi Zhang, Shaun Seaman, Rohit Bhattacharya and Ilya Shpitser. 2026. "A mechanistic characterization of missingness at random." arXiv preprint 2611.22022, submitted 17 November 2026. [Read the open-access preprint](https://arxiv.org/abs/2611.22022).

### 3. Nepal's census improved its quality processes across three rounds, while subnational relevance and release timing lag.

Bidhya Shrestha, Padma Prasad Khatiwada, Samir KC and Pawan Kanel assess the quality of Nepal's census data across the 2001, 2011 and 2021 rounds. Their paper appeared online in the Statistical Journal of the IAOS on 18 November 2026. The full text is behind a subscription. This item therefore draws only on the published abstract, and the paper is the only one of the three that readers cannot open without paying.

The authors use the Plan-Do-Check-Act framework, a quality management cycle in which an organisation plans an activity, carries it out, checks the results and acts on what it finds. They map census operations across the three rounds against that cycle, and they compare this documentary evidence with the views of 52 census data users, producers and policymakers, collected through a questionnaire administered at a workshop. User views are summarised with net agreement scores, which are conventionally the share who agree minus the share who disagree, and with Wilson confidence intervals, which give a more reliable range for a proportion when the sample is small.

They identify 41 operational indicators that reflect technological and procedural advances in the 2021 census. They report that quality management processes strengthened over time through improvements in cartography, training, monitoring and the post-enumeration survey, which is a follow-up survey on a sample of areas that checks how complete and accurate the census count was. Relevance is strongest at the federal level and declines at provincial and local levels, where data needs remain unmet. Timeliness is constrained by delays in releasing results, even though enumeration and post-enumeration activities ran on schedule.

The authors state the main limit themselves: the study does not directly measure changes in statistical accuracy across census rounds. It measures processes and perceptions. A sample of 52 workshop participants is also small. My reading, which the abstract does not state, is that people attending a single workshop may not represent all users. The findings therefore describe how users judged the system and say little about how large the errors in the counts were.

The relevance for India is timing. Census 2027 moved into its population-counting phase on 16 November, and the Home Ministry has published dates for self-enumeration, house-to-house visits and revision rounds. The questions the Nepal paper asks are ones users of the Indian census will face: whether the quality checks are planned and documented, whether results reach states and districts in a usable form, and how soon after enumeration they arrive. I would recommend the paper to statisticians and census users in South Asia, with the reminder that it assesses a quality management process and is not an audit of the counts.

Shrestha, Bidhya, Padma Prasad Khatiwada, Samir KC and Pawan Kanel. 2026. "Assessing census data quality and policy utility in Nepal: A PDCA-based analysis of accuracy, relevance, and timeliness." Statistical Journal of the IAOS. Published online 18 November 2026. DOI 10.1177/18747655261508328. [Abstract and access options (subscription required for the full text)](https://journals.sagepub.com/doi/10.1177/18747655261508328).

## What the three have in common

Each paper concerns a decision made before a number is reported. The Norwegian experiment shows that the choice between an open and a closed question changes the distribution of answers. The missing-data preprint shows that the choice of which variables to include in a model changes whether a standard assumption holds. The Nepal study shows that a statistical office can be judged on the processes that produce its numbers as well as on the numbers.

For a researcher, each suggests a check to carry out before publishing an estimate: test the question format on a small sample with a follow-up probe, write down the mechanism assumed for missing data, and report how long users wait for results as well as how accurate they are.
