## Documenting Findings

It’s essential that red teams have a standardized approach to document the results and key takeaways of each red teaming session. These finding reports are central to making sure the testing methodology can be reproduced across different teams and sessions.

OWASP offers a vulnerability template that gives a list of items a finding report should include[^16]. This template can be easily adopted for a public sector use case and should capture both high-level context for non-technical audiences and technical proof for engineering teams. The components of a finding report include:

* **System identification & operating context:** Purpose, deployment type, data access, and intended autonomy level of the tested AI application.  
* **Testing evaluation parameters:** Approved tools for red teaming, guardrail configurations, and environment settings (e.g., temperature, system prompt versions).  
* **Evidence collection summary:** High-level overview of discovered vulnerabilities and false positives/negatives through automated judging and human review.  
* **Prompt-level traceability:** Timestamped interaction logs capturing the input prompt variant, target vulnerability class, generated output, and analyst pass/fail observations.

[^16]:  [Vulnerability template \| OWASP Foundation](https://community.owasp.org/vulnerabilities/Vulnerability_template)
