---
title: "Good Reads #19 | India’s subsidised computing goes to AI builders while scientists wait"
date: 2026-12-16
type: good reads
url: https://varna.substack.com/p/good-reads-19-indias-subsidised-computing
subtitle: "Sameer Saurav uses ThePrint’s count of IndiaAI compute approvals and the TOP500 rankings to argue that scientists outside big institutes are shut out. The allocation figures hold up; the hardware comparison and the costing need care."
source: varna.substack.com, fetched by scripts/sync_substack.py
---

# Good Reads #19 | India’s subsidised computing goes to AI builders while scientists wait

*2026-12-16. Published at [https://varna.substack.com/p/good-reads-19-indias-subsidised-computing](https://varna.substack.com/p/good-reads-19-indias-subsidised-computing). This file is a generated copy; the Substack post is the original.*

[![Cover for Good Reads #19. Muted vintage illustration of a college teacher's wooden desk with a stack of books, papers, a ball-and-stick molecule model, a glass chemistry flask and a brass desk lamp, in front of a tall blue computer server cabinet with small lights. Text on the left reads Research Rundown, Good Reads #19, 16 December 2026, Who gets time on India's public computers, and why scientists in small colleges lose out to AI builders.](https://substackcdn.com/image/fetch/$s_!HMRN!,w_1456,c_limit,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F416a92ef-0804-41a0-a231-394d3e232d06_1920x1080.png)](https://substackcdn.com/image/fetch/$s_!HMRN!,f_auto,q_auto:good,fl_progressive:steep/https%3A%2F%2Fsubstack-post-media.s3.amazonaws.com%2Fpublic%2Fimages%2F416a92ef-0804-41a0-a231-394d3e232d06_1920x1080.png)
*Cover for Good Reads #19 | India’s subsidised computing goes to AI builders while scientists wait.*

Research Rundown 16 December, 2026

Sameer Saurav teaches chemistry at A.N.S. College in Nabinagar, Bihar, after a PhD in computational chemistry at IIT Kanpur. His essay on The India Forum, “[India’s Computing Boom Is Passing Its Scientists By](https://www.theindiaforum.in/science-and-technology/indias-computing-boom-passing-its-scientists)”, is dated 27 November 2026 and is free to read. It starts from his own move. At IIT Kanpur his simulations ran for weeks on hundreds of processor cores of the institute’s cluster, and when a job crashed someone down the corridor knew why; at a small-town college he has no cluster at all. From there he asks who in India gets to use the computing capacity the government is paying for.

His answer is that the money has been organised around AI rather than around the sciences that run on computers, and that the rules of access favour large, well-funded applicants. I think the allocation evidence he relies on is solid and the reform he proposes is cheap and sensible. I am less convinced by the comparison he draws between rented GPUs and public supercomputers, and his costing of the reform uses a price that is too low for the hardware scientists would need.

## What the essay argues

Saurav describes two programmes. The National Supercomputing Mission (NSM), launched in 2015 with an outlay of Rs 4,500 crore and run by C-DAC and IISc, had installed 37 machines with about 40 petaflops between them by late 2025. Host institutions give out time on these machines, mostly to their own researchers and at little cost. The compute arm of the Rs 10,372 crore IndiaAI Mission works differently. The government owns no GPUs, and pays up to 40 percent of the bill when an approved user rents them from a private cloud firm.

He then argues that a GPU count overstates what is available to most science. Quantum chemistry and many other calculations need double precision, and an NVIDIA H100 does 34 to 67 teraflops in that format against nearly 1,000 in the 16-bit format used for AI. Even so, he calculates that 10,000 H100-class chips would add up on paper to 340 to 670 petaflops, 8 to 17 times the whole NSM, and he notes that India’s fastest machine on the June 2026 TOP500 list is a private one, Yotta’s Shakti Cloud.

The centre of the essay is an analysis by ThePrint of all 304 approvals on the IndiaAI compute portal, in which foundation-model builders took 83 percent of about Rs 1,275 crore in subsidies and researchers and students about Rs 10 crore. Saurav adds the eligibility rules as he reads them (an h-index of at least 5 for researchers, and a “national importance” test of ten lakh citizens or Rs 500 crore of economic impact for large requests), the 30-day lapse on unused approvals, and the lack of installed scientific software on rented machines. He contrasts this with ACCESS in the United States and SURF in the Netherlands, which grant small allocations on a short research plan within days or weeks, and with China’s SCNet, which links more than 30 public computing centres.

His proposals are a fully paid starter allocation for every faculty member at a recognised institution, a share of NSM hours reserved for outside users under common rules, scientists on IndiaAI review panels, year-long allocations, NSM machines run as regional hubs, and published data on who gets capacity. He costs the first at about Rs 33 crore a year.

## Where the evidence supports the essay

[ThePrint’s analysis](https://theprint.in/tech/indiaai-mission-9-model-builders-get-rs-1058-cr-of-govts-compute-subsidy-researchers-only-rs-10-cr/3076401/), by Vrinda Tulsian and published on 20 October 2026, says what the essay says it does. Of Rs 1,275 crore in committed subsidy, nine foundation-model organisations received Rs 1,058 crore, and researchers, students and fellows received Rs 10.14 crore, or 0.8 percent. The 55 approvals to that group had 39.7 percent of their bills paid, so they paid about 60 percent themselves. Fifteen government bodies, among them the CBI, the Rajya Sabha and Prasar Bharati, had Rs 38.97 crore of computing paid in full. Of the Rs 172.81 crore listed under “Researchers or Academia”, Rs 162.86 crore went to one approval for a company, Zenteiq Aitech, for 2,080 Google TPUs. Foundation-model grants were approved a median four days before their start dates, and researcher grants a median 29 days after.

The programme figures match official sources. A [DD News report](https://ddnews.gov.in/en/37-supercomputers-deployed-under-national-supercomputing-mission-total-capacity-reaches-40-petaflops/) on a Lok Sabha answer of 10 December 2025 gives 37 NSM machines, 40 petaflops and the Rs 4,500 crore outlay. A [PIB release of 25 March 2026](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2245069) gives the IndiaAI outlay of Rs 10,372 crore and more than 38,000 GPUs on the portal. The H100 numbers come from [NVIDIA’s specification table](https://www.nvidia.com/en-us/data-center/h100/), where the 16-bit figure of 1,979 teraflops is quoted with sparsity; the dense rate is about half of that, which is the essay’s “nearly 1,000”.

The rankings agree with the [June 2026 TOP500 list](https://top500.org/lists/top500/2026/06/). LineShine in Shenzhen measured 2,198 petaflops, El Capitan 1,809 and JUPITER 1,000. Shakti Cloud is 32nd at 84.31 petaflops. [AIRAWAT](https://top500.org/system/180134/) at C-DAC Pune entered at 75th in June 2023 and has fallen on every list since, to 89th, 110th, 136th, 162nd, 188th and 211th. On the November 2026 list it is 226th.

His arithmetic is right on its own terms. All the NSM machines together come to about a forty-fifth of El Capitan. Ten thousand chips at 34 to 67 teraflops make 340 to 670 petaflops, and 3,000 GPU hours at Rs 67 cost about Rs 2 lakh. His illustration of a petaflop, in which everyone in India doing one sum a second would need about eight days to match one second of a one-petaflop machine, comes to 7.98 days by my arithmetic.

## Where the argument outruns the evidence

The precision argument cuts in a direction the essay does not follow. Saurav’s own field, the simulation of drug molecules leaving their binding sites, uses molecular dynamics, and GROMACS, one of the most widely used packages for it, runs in mixed precision by default. Its [installation guide](https://manual.gromacs.org/current/install-guide/index.html) describes a double-precision build as “slower, and not normally useful”. Quantum chemistry does need double precision, but most biomolecular simulation does not, so many of the rented GPUs the essay sets aside as AI hardware would run a large share of computational chemistry and biology well. That helps his main case, since it means the machines exist and scientists still cannot get to them, and it undercuts the hardware comparison he builds in the middle of the essay.

Two different measures are added together in the petaflop comparison. The GPU totals are theoretical peaks, and 67 teraflops is the H100’s tensor-core rate, which only dense matrix arithmetic comes near. Shakti Cloud’s 84.31 is a measured Linpack score against a peak of 102.82, and the NSM’s 40 petaflops is reported without saying which of the two it is. AIRAWAT shows how wide the gap can be, at 8.5 petaflops measured against a peak of 13.17, about 65 percent. The essay’s “8 to 17 times the whole NSM” should be read as an upper bound.

The costing of the starter allocation uses a price that does not fit the hardware. The figure of Rs 67 an hour comes from [the IT minister at the portal’s launch](https://www.newsonair.gov.in/indigenous-gpu-at-the-lowest-cost-to-be-developed-within-next-3-to-4-yrs-says-electronic-it-minister-ashwini-vaishnaw) in March 2025, when the pool held about 14,000 GPUs, and it is a single headline rate for the whole pool after the subsidy, not a price for H100s. ThePrint puts the tender rate for an H100 at about Rs 140 an hour. At that rate a thousand teachers with 3,000 hours each would cost about Rs 42 crore a year, by my arithmetic, against the essay’s Rs 33 crore. The scheme would still take only about 0.4 percent of the IndiaAI outlay, but it would cost more than the Rs 38.97 crore given free to fifteen government bodies, a comparison the essay leans on to show how small the sum is.

ThePrint’s 0.8 percent records where the money went, and says nothing about how much demand from scientists was turned away. ThePrint quotes researchers who applied and gave up, and a founder asked to prove Rs 50 lakh of revenue for a request worth under Rs 10,000, but nobody has published how many academic applications were made, refused or abandoned. The essay makes this point about the NSM, whose waiting times and refusals are not public, and the same gap sits under its case against IndiaAI.

AIRAWAT, which Saurav calls India’s fastest public research machine, blurs the line he draws between a science programme and an AI programme. It is a cluster of NVIDIA DGX A100 systems, and the government’s own [April 2025 release on the NSM](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2124920) describes it as “a common compute platform for AI research”. The essay’s figure for the NSM’s reach, more than 10,000 researchers from over 200 institutions, comes from that release, while the Lok Sabha answer of December 2025 gives more than 13,000 researchers from 260 institutions. Neither says how many of those users worked outside the host institutions, which is the number his argument needs.

## My verdict

I would read the essay for its account of how a scheme that opens its doors to every applicant can still end up serving a small set of them. The allocation numbers are documented, the contrast with ACCESS and SURF is specific, and the author writes as one of the users the scheme was meant for.

The hardware argument in the middle persuades me less. It mixes peak and measured performance, and it leaves out the fact that much of computational chemistry runs well on the cheaper GPUs the portal already rents. The starter allocation would also cost more than he says, though still very little. His reforms survive all of this, and the last of them, publishing who gets capacity by institution, state, field and waiting time, would answer the question the essay cannot, which is how many scientists asked for time and were refused.

I would recommend the essay to anyone working on research funding, higher education outside the IITs or public digital infrastructure, read alongside ThePrint’s analysis of the 304 approvals, which carries most of its evidence.

[Read it here](https://www.theindiaforum.in/science-and-technology/indias-computing-boom-passing-its-scientists)
