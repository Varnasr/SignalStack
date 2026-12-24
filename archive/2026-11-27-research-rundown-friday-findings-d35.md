---
title: "Research Rundown | Friday Findings | 27 November 2026"
date: 2026-11-27
type: friday findings
url: https://varna.substack.com/p/research-rundown-friday-findings-d35
subtitle: "Poverty nowcasts, rural air pollution, a school hygiene trial, maternal nutrition in Bangladesh, and early evidence on AI and work."
source: varna.substack.com, fetched by scripts/sync_substack.py
---

# Research Rundown | Friday Findings | 27 November 2026

*2026-11-27. Published at [https://varna.substack.com/p/research-rundown-friday-findings-d35](https://varna.substack.com/p/research-rundown-friday-findings-d35). This file is a generated copy; the Substack post is the original.*

[![Research Rundown cover for: Research Rundown | Friday Findings | 27 November 2026](https://substackcdn.com/image/fetch/$s_!PWBC!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fb0dbc105-478f-496a-8140-c94d7744fea0_1920x1080.png)](https://substackcdn.com/image/fetch/$s_!PWBC!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2Fb0dbc105-478f-496a-8140-c94d7744fea0_1920x1080.png)
*Cover for Research Rundown | Friday Findings | 27 November 2026. Illustration made with Canva.*

Friday Findings 27 November 2026

This week's papers share a concern with what a measurement can and cannot show. A model that nowcasts poverty produces a number before any survey has been fielded. A network of low-cost sensors finds that air pollution is higher in villages than in the city that dominates the monitoring data. A school trial finds that children learned about germs without washing their hands more often. Each result depends on knowing exactly what was measured, by whom, and over what period.

Three of the seven papers are preprints that have not been through peer review, and two of those rest on small interview samples. I say so in each entry. Seven papers are worth examining this week.

## The papers

### 1. A new IMF working paper nowcasts India's poverty rate at 2.36 per cent for 2025, but the figure is a model output scaled from an old survey.

Jing Xie, Anji Yang and Paul Cashin ask whether India's poverty rate can be tracked between household consumption surveys. Their IMF Working Paper WP/26/252, released in November 2026, builds a three-stage nowcast. First, monthly indicators are used to estimate quarterly real GDP growth with seven methods, including random forest and XGBoost, which are machine-learning models that learn patterns from past data. Second, the estimated growth in GDP per person is passed through to household consumption at a rate of 0.7, so that a 1 per cent rise in GDP per person raises average consumption by about 0.7 per cent. The most recent consumption distribution is then scaled up by that amount and poverty rates are read from it. Third, the authors test whether Google search trends and satellite data improve the estimates.

The authors check the method against the World Bank's estimate for 2022-23, which is based on the Household Consumption Expenditure Survey (HCES). At the US$3.00 per day line, in 2021 purchasing-power-parity prices, the survey-based poverty rate is 5.25 per cent and the average nowcast is 4.78 per cent. At US$4.20 a day the figures are 23.89 and 22.66 per cent, and at US$8.30 a day they are 82.06 and 78.13 per cent. The nowcast is lower than the survey estimate at every line. Projecting forward, the authors report that the mean nowcast for extreme poverty falls from 5.25 per cent in 2023 to 2.36 per cent by 2025.

The limits are stated in the paper. The distributions of the 2011-12 National Sample Survey and the 2022-23 HCES have not been harmonised, so the authors describe their 2022 comparison as an indicative assessment that falls short of a strict out-of-sample test. The method scales every household by the same growth rate, which the authors note overstates consumption at the top of the distribution. Google search and satellite data add little to the accuracy of the estimates.

My own reading is that the 2.36 per cent figure depends on an assumed pass-through rate and on proportional growth for all households. It is a projection that no survey has yet measured, and it should be described that way when quoted.

I would recommend this paper to researchers who work on poverty measurement, to journalists who report poverty numbers, and to anyone who needs to see how a nowcast is built.

Paper: Xie, Jing, Anji Yang, and Paul Cashin. 2026. "Real-time Poverty Monitoring Using GDP Nowcasts: Evidence from India." IMF Working Paper WP/26/252. Released November 2026.

[Read the open-access paper](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026252-source-pdf.pdf).

### 2. Air pollution in rural areas around Delhi is about 20 per cent higher than in the city, and satellite products show the opposite.

Mark Campmier, Joshua Apte and colleagues placed low-cost PM2.5 sensors at 49 sites in the Delhi region, 32 rural and 17 urban, along a transect of about 160 kilometres. PM2.5 refers to fine particles smaller than 2.5 micrometres, which are linked to lung and heart disease. The sensors recorded from July to November 2024. The paper was published online in the Proceedings of the National Academy of Sciences on 23 November 2026.

The authors report that PM2.5 at rural sites exceeded urban levels by about 20 per cent in every month of the study. They split the 2-minute readings into a baseline and a short-lived "peak" component, which captures nearby smoke plumes. The peak component accounts for most of the rural excess, and rural sites show sharp peaks in the early morning and the evening that are absent in the city. The sensor data cannot identify what produces the peaks, and the authors report that stubble burning does not explain the gradient. They also find that satellite-derived PM2.5 estimates place the hotspot in the urban core. They explain this by the midday overpass time of the satellites and their coarse spatial resolution, since the rural peaks occur at other times of day.

The authors list their limits. The sensors may read low for some particle sizes, urban hotspots such as traffic junctions are probably missed, and the study covers one region over five months. A sensor network of this size is not a population sample, and I would not treat the 20 per cent figure as a national estimate.

My inference is that anyone attaching satellite or urban-station pollution values to rural survey respondents may misclassify their exposure. I would recommend this paper to environmental health researchers and to survey analysts who link household data to pollution grids.

Paper: Campmier, Mark J., Sofiya Rao, Amarendra Singh, and colleagues, including Joshua S. Apte. 2026. "Rural outdoor air pollution exceeds urban levels in the Delhi megacity region." Proceedings of the National Academy of Sciences. DOI 10.1073/pnas.2526851123. Published online 23 November 2026.

[Read the open-access paper](https://www.pnas.org/doi/10.1073/pnas.2526851123).

### 3. A school trial in Uttar Pradesh raised children's knowledge about hygiene and improved toilets, but observed handwashing did not change.

G. Hornsby, J. Winter, J. Davis and colleagues report a cluster randomised controlled trial in 200 government primary schools in one district of Uttar Pradesh. A cluster trial assigns whole schools to treatment, with every child in a school sharing the same assignment. Schools were randomly placed in one of four groups: a play-based hygiene curriculum of 12 sessions for grades 1 to 4 (47 schools), a third-party toilet operation and maintenance service (53 schools), both together (52 schools), or neither (48 schools). The authors filed a pre-analysis plan in advance. The paper appeared in PLOS Global Public Health on 20 November 2026.

Enumerators surveyed about 20 pupils each in grade 1 and grade 4 per school, and made unannounced visits to observe toilets and handwashing. The curriculum raised the odds that a child correctly answered a question about germs by a factor of 7.54 (95 per cent confidence interval 3.13 to 18.16), and by 9.67 when combined with maintenance. The maintenance service raised the odds that toilets were unlocked, by a factor of 2.72 when delivered alone. Observed handwashing with water or soap did not differ between groups. For the curriculum alone the odds ratio was 0.97 (0.76 to 1.24). Observed toilet use rose slightly in the maintenance groups, but the result was not statistically significant after adjusting for multiple tests.

The authors note that the findings apply only to schools that already had separate toilets for boys and girls and an improved water source, that group handwashing before the midday meal was not observed, and that they changed the primary handwashing outcome from "with soap" to "with water and/or soap" because soap data had little variation. They report this as a deviation from the protocol.

I would recommend this paper to people who design school sanitation programmes. Its reliance on direct observation, which avoids pupil self-report, makes the finding on behaviour more believable.

Paper: Hornsby, G., J. Winter, J. Davis, and colleagues. 2026. "School WASH education and infrastructure maintenance improve student knowledge and facilities but are insufficient for behavior change." PLOS Global Public Health 6(11): e0007635. DOI 10.1371/journal.pgph.0007635. Published 20 November 2026.

[Read the open-access paper](https://journals.plos.org/globalpublichealth/article?id=10.1371/journal.pgph.0007635).

### 4. Multiple micronutrient supplements in pregnancy lowered low birth weight across rural Bangladesh, with no sign that the benefit varied by location.

M. de Boer, K. P. West Jr and colleagues re-analyse the JiVitA-3 trial, a large cluster randomised trial in Gaibandha district in north-west Bangladesh that ran from 2008 to 2012. The trial compared multiple micronutrient supplements with iron and folic acid alone for pregnant women. This secondary analysis uses the geographic coordinates of 21,975 singleton live births to map risk and to test whether the effect of supplements differed across space. It appeared in Public Health Nutrition on 25 November 2026.

Low birth weight and thin mid-upper arm circumference in infancy were more common in the more rural east of the study area. Supplements reduced the risk of low birth weight, with a risk ratio of 0.86 (95 per cent confidence interval 0.83 to 0.90). The prevalence was 28 per cent with iron and folic acid and 24 per cent with the multiple micronutrient supplement. The authors report lower risk of thin arm circumference at birth, one month and three months, and no effect at six or twelve months. They conclude that the benefit did not differ meaningfully across the study area, which supports universal distribution, and that other interventions are needed beyond infancy.

The authors state that this is a secondary, exploratory analysis that was not specified in advance and "should be interpreted as hypothesis generating". Location errors in GPS data would tend to hide real differences, and cut-offs for arm circumference in infants under six months are not formally standardised.

The trial is old, but I would recommend the paper to anyone following the Indian debate on replacing iron and folic acid tablets in antenatal care, and to researchers who want an example of using survey or trial geocodes to test whether a programme works equally well everywhere.

Paper: de Boer, M., K. P. West Jr, and colleagues. 2026. "Spatial trends in multiple micronutrient supplementation effects on low birth weight and infant wasting in rural Bangladesh: a secondary geospatial analysis of the JiVitA-3 randomised controlled trial." Public Health Nutrition 29(1): e245. DOI 10.1017/S1368980026103681. Published online 25 November 2026.

[Read the open-access paper](https://doi.org/10.1017/S1368980026103681).

### 5. Bangladeshi online freelancers say generative AI is replacing others' work, yet they feel compelled to use it themselves. This is a small interview study and a preprint.

Naim Bin Hasan of Syracuse University interviewed 30 online freelancers who work on platforms such as Upwork and Fiverr. The interviews were conducted in Bangla between May and August 2025. The sample was recruited through personal networks and Facebook groups and consists of 21 men and 9 women, 25 of them students. The paper was posted to arXiv on 20 November 2026 and has not been peer reviewed.

Twenty-one of the 30 used generative AI in their own work, and 16 said it was replacing freelance work. Eleven of those 16 located the replacement among other people, such as beginners or workers in other sectors. Ten said it forced them to update their skills. The author names this pattern the "adoption bind": each freelancer adopts AI to stay competitive, while the same tools in the hands of rivals and clients lower what the market pays. Only 3 participants described price pressure directly, and one said logos that once sold for at least US$5 now go for one to three dollars.

The limits are large. The counts describe this sample only and say nothing about Bangladeshi freelancers in general. The accounts are self-reported and date from mid-2025. The author did all of the coding, with a language model producing a first pass that he then checked, so there is no independent second coder. He states that no participant said their own AI use had lowered their prices, and that the adoption bind is a proposition to test and has not been measured as an effect.

I would recommend this paper to labour economists who want a hypothesis about entry-level platform work to test with survey data, and I would not cite it for the size of any effect.

Paper: Hasan, Naim Bin. 2026. "Using the Tool That Replaces You: Generative AI and the Adoption Bind among Bangladeshi Platform Freelancers." arXiv:2611.28377 [cs.CY]. Submitted 20 November 2026. Preprint.

[Read the open-access paper](https://arxiv.org/abs/2611.28377).

### 6. Pakistani teachers hand tasks to generative AI when an external standard defines a correct answer. This is a small interview study and a preprint.

Muhammad Saleh Farooq, Muhammad Ahmad Khan and Muhammad Jon Raza interviewed 18 people in Punjab, Pakistan: 13 teachers, 4 administrators and 1 student. The interviews took place between March and October 2026 in Lahore, Multan and surrounding areas. The teachers worked in 6 government schools, 5 private schools, one NGO and one vocational institute. The authors coded each teacher's position on 10 to 12 school tasks, from no AI use to substantial AI assistance. The paper was posted to arXiv on 20 November 2026 and is a preprint.

Nine of the 13 teachers accepted AI drafts or substantial help for lesson planning, and nine for quizzes and tests. For writing learning objectives, ten limited AI to formatting, ideas or checking, one excluded it, and none accepted an AI draft. Eleven excluded AI from encouragement and emotional support. The authors call the central pattern "standard-anchored delegation": teachers hand a task to AI when a textbook or rubric defines a correct output and the teacher can check it. Private-school teachers reported stronger institutional support, with 4 of 5 rating it strong against none of the 6 government-school teachers, and the authors note that the Punjab School Education Department had issued no guidelines on teachers' use of generative AI at the time of the study.

The study covers 18 people recruited through purposive sampling and institutional referrals. It records what participants said they do or would do, and the authors did not observe their practice. Student views come from one participant and no parents were interviewed.

My inference is that the divide between government and private schools in support for teachers is likely to look similar in several Indian states, though this paper cannot show it. I would recommend it to education departments that are drafting guidance on AI in classrooms.

Paper: Farooq, Muhammad Saleh, Muhammad Ahmad Khan, and Muhammad Jon Raza. 2026. "Standard-Anchored Delegation in Teachers' Use of Generative AI." arXiv:2611.27533 [cs.HC]. Submitted 20 November 2026. Preprint.

[Read the open-access paper](https://arxiv.org/abs/2611.27533).

### 7. US firms more exposed to AI agents posted fewer jobs after a major agent release, mostly for non-senior roles. This is a preprint, and it measures job postings.

Nicola Borri, Anton Cheremukhin, Yukun Liu and Aleh Tsyvinski combine data from OpenRouter, a service through which people use many AI models, with 34.8 million US job postings from Lightcast covering 1,784 listed parent firms. They construct an "agentic beta" for each firm, which measures how closely its stock return moves with weekly growth in the use of AI agents, meaning AI systems that carry out multi-step tasks on their own. The paper was posted to arXiv on 20 November 2026 and revised on 23 November. It is a preprint. The authors' event study uses the release of Claude Code 2.0 in September 2025.

A firm with an agentic beta one standard deviation higher had 2.11 per cent lower posting growth over six months and 3.20 per cent over nine months, with controls. In the event study, the more exposed firms showed 4.73 per cent lower six-month posting growth after the release. The decline is concentrated in non-senior jobs and is statistically insignificant for senior jobs. Posted wages show no robust decline.

The results are predictive associations for postings by US public firms, and they do not measure actual employment. The event study also relies on a parallel-trends assumption, meaning exposed and unexposed firms would have moved together without the release. Nothing in the paper speaks to India, and I would not read it as evidence of job losses here.

I would recommend this paper to labour economists who want to see how stock-market data and job-posting data can be combined to study a technology that is hard to observe directly.

Paper: Borri, Nicola, Anton Cheremukhin, Yukun Liu, and Aleh Tsyvinski. 2026. "The Rise of Agents and the Labor Market." arXiv:2611.27210 [econ.GN]. Submitted 20 November 2026, revised 23 November 2026. Preprint.

[Read the open-access paper](https://arxiv.org/abs/2611.27210).

## What I would read first

The Uttar Pradesh school trial is my first recommendation this week. It has a pre-specified design, uses direct observation of behaviour, and reports a result that a knowledge test alone would have missed. The Delhi sensor study is a close second because it shows that the place a pollution monitor sits can change the answer to the question of who is more exposed.

The IMF nowcast deserves careful reading by anyone who may quote its 2025 figure. The Bangladesh trial analysis is useful as an example of testing equity of effects with geocodes, but its authors are clear that it is exploratory.

The three preprints should be read as hypotheses. Two are small interview studies and the third measures job postings in the United States. Across all seven papers, each outcome describes one specific thing, such as a modelled rate, a sensor reading, a test score or a posting count. A conclusion about welfare needs further evidence beyond it.
