## Components of Red-Teaming Finding Report

To translate adversarial testing from probing exercises into a governance deliverable, the AI Innovation Lab recommends that red teams standardize how evidence is captured, structured, and reported. The table below outlines the six core components of a finding report, detailing the standard content and governance purposes recommended to maintain a useful report.

| Finding Report Component | Core Considerations | Governance & Operational Purpose |
| :---- | :---- | :---- |
| **Application identification & operating context** | • Application name, deploying agency, intended purpose, and target users<br>• Types of data that application has access to<br>• Technical architecture, underlying models, and cloud integrations | Establishes the baseline risk and scope of an application before evaluating test results. |
| **Evaluation plan & red teaming parameters** | • Red teaming tools & frameworks used (e.g., Promptfoo, PyRIT)<br>• Degree of automation used in red teaming (i.e., attacks that were automated vs. human-led)<br>• Active model parameters (e.g. temperature, system prompt version)<br>• Synthetic dataset composition, including demographic profiles and language/dialect variants<br>• Testing environment details, and confirmation that red teaming does not touch production instances | Ensures model conditions are fully reproducible across teams and verifies that safety boundaries are active during probing. |
| **Evidence collection summary** | • Number of tests run, by vulnerability class<br>• Vulnerabilities discovered, and false positives/negatives identified through automated and human review | Gives a high-level picture of what was found and how much confidence to place in the results. |
| **Prompt-level traceability log** | • Timestamped logs with unique session/prompt IDs<br>• Target vulnerability classes<br>• Exact inputs, including synthetic user context or uploaded files<br>• Observed application response or behavior | Allows the application team to reproduce each failure and investigate its root cause[^17].  |
| **Severity assessment & scoring** | • Exploitability and impact reasoning<br>• Identified vulnerabilities and recommendations on what to fix before/after deployment | Explains how each technical finding translates to real-world risk, as input to the application team’s prioritization. |
| **Suggested directions** | • Likely root causes (the red team’s hypotheses)<br>• Possible technical or non-technical remediation directions | Gives the application team a starting point for fixes. |

**Note:** While they should provide instructions on how to reproduce issues or recommendations for remediations, it is not the red team’s responsibility to patch vulnerabilities on the application themselves. After fixing vulnerabilities, application developers can reengage the red team to rerun targeted probes to make sure that the fixes hold.

[^17]:  [Systematizing the Reporting of AI Red-Teaming \| Center for Security and Emerging Technology](https://cset.georgetown.edu/publication/systematizing-the-reporting-of-ai-red-teaming)
