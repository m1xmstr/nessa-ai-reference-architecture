# Commission a website or a computation

Start with two questions. What file do you need when the work is done? How will you decide whether to use it? A useful brief can fit in a paragraph when those answers are clear.

## A website you can take with you

A fictional repair café needs an event site for visitors and volunteers. The brief supplies the opening time, venue, policy and contact address. Ask the first agent to organize that information around the visitor’s decisions. Review the handoff and give the builder a direction for the navigation. Open the site at phone width, follow a section link and check that the contact link opens the address you supplied.

For the one-page package, download the ZIP and open the included `index.html` in a browser. You can edit the files and put them on a static host of your choice. Accepting appointments or collecting payments would require additional services. [Copy the café brief](../examples/project-briefs/repair-cafe-website.txt) · [Open the website example](https://aizipzap.com/examples/website-build?utm_source=github&utm_medium=referral&utm_campaign=outcome_projects)

For a larger site, choose **Three linked pages** in the planner. The first agent can outline what each audience needs. After you approve its handoff, the builder writes a homepage and two separately generated interior pages. Download and extract the complete ZIP, keep the three HTML files together, and follow each menu link. The public example includes a finished three-page site you can open before ordering. [Browse the three-page example](https://aizipzap.com/examples/files/website/three-page/index.html?utm_source=github&utm_medium=referral&utm_campaign=outcome_projects)

## A mathematical result with a known cross-check

Investigate the fourth-degree polynomial `x⁴ − 4x³ + 5x² − 4x + 4` on the real interval [−3, 3] and inspect its complex roots. Its factorization is `(x − 2)²(x² + 1)`, so the expected roots are 2 with multiplicity two, i and −i. This gives a reader a reference independent of the solver. Inspect the computed roots, their multiplicities and residuals. A residual records how close the polynomial comes to zero at a reported answer. The linked public sample uses the different polynomial `x⁵ − x − 1`. To try the repeated-root brief, replace the sample coefficients in the planner before funding it. In the completed project ZIP, open `roots.csv` and compare the root checks. From the extracted folder, `node reproduce.js` reads `settings.json` and writes the numerical result to standard output. This also works offline with Node.js installed.

Enter the coefficients in descending powers, keeping a zero wherever a power is missing. The numerical lab accepts degree 1–8 polynomials with integer coefficients. [Copy the polynomial brief](../examples/project-briefs/polynomial-audit.txt) · [Open the mathematical example](https://aizipzap.com/examples/polynomial-roots?utm_source=github&utm_medium=referral&utm_campaign=outcome_projects)

## An experiment you can repeat

Compare two and three desks serving a fictional check-in line. Give both staffing plans the same simulated arrivals and service durations. Set 12 arrivals per hour, eight completions per hour per desk, 300 customers in each run, 30 replications and seed 42.

For this setting, the modeled average waits are about **8.98 minutes** with two desks and **1.18 minutes** with three. The treatment-minus-control change is about **−7.79 minutes**, with a paired 95% Monte Carlo interval of approximately **−9.10 to −6.49 minutes**. These numbers describe the simulated queue under its assumptions. Compare the assumptions with real arrival and service records before changing staffing. Open the per-replication CSV in a spreadsheet. Change the seed in your local copy of `settings.json` and run `node reproduce.js` inside the extracted folder to see sampling variation, or change the arrival rate to ask a different operational question. [Copy the experiment brief](../examples/project-briefs/check-in-queues.txt) · [Open the queue example](https://aizipzap.com/examples/queue-experiment?utm_source=github&utm_medium=referral&utm_campaign=outcome_projects)

## Read the price before funding

The estimate displays the initial payment, metered agent work and the fee for building the deliverable. A two-agent, one-page website starts with $10 in prepaid balance. The one-page build costs $6 and the two agent steps cost up to 90¢ combined. One completed job can therefore use up to **$6.90 of that $10**, leaving at least $3.10 for future work if started from exactly $10. The initial deposit and the completed job’s usage are separate numbers. Another job can need a refill when the remaining balance is below its maximum charge.

For a two-agent, three-page website, the starting payment is $20. The completed build costs $15. The strategist makes one model pass, and the builder makes a separate pass for each of the three pages. Together, those four passes cost up to $1.80, for a **$16.80 job maximum**.

Choose the number of jobs, inputs and team size that match your work. Check the quoted maximum before purchasing. [Plan a project](https://aizipzap.com/?utm_source=github&utm_medium=referral&utm_campaign=outcome_projects)
