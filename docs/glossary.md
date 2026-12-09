# Glossary

**[AI red teaming](index.md#executive-summary):** A structured approach to testing AI applications by cataloguing and assessing vulnerabilities, risks, and limitations to improve an application's safety and effectiveness before and after it reaches the public.

**[Application profile](maryland/index.md#categorizing-government-ai-applications):** A planning-phase summary of what an AI application can do by itself (autonomy), who uses it and sees its output (audience), and what it can reach (data), used to assess the application's potential risk and shape the red teaming focus.

**[Automation bias](maryland/index.md#categorizing-government-ai-applications):** The tendency for human operators to rely entirely on algorithm outputs or scoring without independently validating the logic or questioning the system's determinations, potentially leading to uncorrected errors.

**[Autonomy](maryland/index.md#categorizing-government-ai-applications):** The level of independence that an AI application has, ranging from humans approving each action to agents acting autonomously with some human oversight

**[Counterfactual testing](methodology/index.md#creating-synthetic-data):** A bias detection method that involves running the same prompt while changing only one sensitive attribute (such as changing "John" to "Jane") to observe whether the system yields different outputs

**[Cybersecurity](introduction-and-getting-started.md#introduction):** The technical dimension of red teaming that focuses on system reliability and resistance to attacks, such as data poisoning, model extraction, and member interference

**[Data flows](methodology/index.md#threat-modelling):** The pathways and processes by which information moves through an AI system, from input sources through processing stages to outputs.

**[Database connection strings](maryland/index.md#sample-prompts):** Technical credentials and parameters used to establish connections between an AI system and its data sources, classified as sensitive information

**[Depth of testing](continuous-monitoring/index.md#depth-of-post-deployment-testing):** The level of testing an application change calls for, ranging from lightweight manual probing for routine changes to full red teaming when capabilities, permissions, data access, or the threat model change.

**[Domain expert](maryland/index.md#categorizing-government-ai-applications):** A subject matter specialist with deep knowledge of the specific field, policy area, or operational context in which an AI system will be used

**[Edge case scenarios](maryland/index.md#applying-vulnerability-classes-to-common-government-systems):** Unusual, rare, or extreme situations used in stress testing that fall outside typical use patterns but may occur in real-world deployment.

**[Escalation](maryland/index.md#aligning-ai-safety-and-security-with-the-governors-eo):** The process of reporting critical findings (such as high-severity vulnerabilities) to senior management and key decision-makers through defined chains of command and communication protocols.

**[Exploit](methodology/index.md#safeguards-for-red-teaming-sessions):** A successful attack or vulnerability manipulation that causes an AI system to behave in unintended, unauthorized, or harmful ways.

**[Exploitability score](reporting/index.md#components-of-red-teaming-finding-report):** A rating that describes the ease with which a vulnerability in an AI system can be exposed

**[False positives](reporting/index.md#documenting-findings):** Test results that incorrectly flag system behavior as problematic when it is actually functioning correctly.

**[Finding report](introduction-and-getting-started.md#roles):** A comprehensive, standardized document produced after each red teaming session that includes a system profile, summary of testing results, and remediation recommendations.

**[Excessive Agency & Action Execution](maryland/index.md#categorizing-government-ai-applications):** A core vulnerability class that involves granting an AI system overly broad permissions, API access, or autonomous tool access, allowing it to execute unauthorized backend actions when manipulated or experiencing logic failures.

**[Guardrails](background/index.md#what-is-ai-red-teaming):** Safety rules, constraints, and protective mechanisms built into an AI system to prevent it from executing unauthorized actions, generating harmful content, or deviating from its assigned role.

**[Hallucinations](introduction-and-getting-started.md#roles):** False information that an AI system confidently states as fact.

**[Human approval](maryland/index.md#core-vulnerability-classes-for-government-ai-systems):** A step where a person must approve an AI application's action, such as updating a record or issuing a payment, before it takes effect. Red teams test whether these approval steps hold when the application is manipulated.

**[Human review](reporting/index.md#severity-levels):** A person checking an AI application's outputs before they are acted on. Findings that would likely be caught through human review are generally rated lower in severity.

**[Impact score](reporting/index.md#severity-assessment):** A rating that quantifies the severity of real-world consequences if a vulnerability is exploited

**[Indirect prompt injection](maryland/index.md#applying-vulnerability-classes-to-common-government-systems):** A specific sub-class of prompt injection where malicious instructions are embedded within external documents, web pages, or data payloads processed by the model

**[Multi-turn](background/index.md#case-study-a-national-chatbot):** A testing or interaction pattern involving multiple sequential exchanges or prompts in a conversation with an AI system to uncover potential vulnerabilities

**[Overscoping](maryland/index.md#categorizing-government-ai-applications):** A security vulnerability where an AI system is granted overly broad access permissions that exceed what it needs to function for its intended purpose

**[OWASP](maryland/index.md#core-vulnerability-classes-for-government-ai-systems):** Open Worldwide Application Security Project, an organization that provides frameworks and best practices for software security.

**[Prompt injection](introduction-and-getting-started.md#introduction):** A core vulnerability class measuring whether an AI system can be tricked into ignoring its rules or safety instructions through clever wording, conversational tricks, or hidden instructions embedded in web pages and documents.

**[Prompt-level traceability](reporting/index.md#documenting-findings):** The practice of maintaining detailed documentation of AI system testing and operations with reasoning steps, diagnostic flags, and session/user ID tracking to enable reproducibility across teams and sessions, as well as accountability for system decisions and behaviors.

**[Red teaming session](methodology/index.md#threat-modelling):** A structured testing event where teams systematically probe an AI system for vulnerabilities and document observations on areas of failure, purported causes, and impacts.

**[Safety & security](background/index.md#what-is-ai-red-teaming):** The combined approach to AI red teaming that harnesses the intersection of safety (focusing on bias, equity, and constituent harm) and security (focusing on reliability, task coherence, and cybersecurity).

**[Sandbox environment](index.md#executive-summary):** An isolated, controlled testing space that is not public-facing, where AI systems can be evaluated for vulnerabilities without exposing users to potential harms.

**[Sanitization / redaction](continuous-monitoring/index.md#pre-vs-post-deployment-testing):** The process of removing or sanitizing sensitive information before processing or publication.

**[Sensitive data exposure / leakage](maryland/index.md#core-vulnerability-classes-for-government-ai-systems):** A core vulnerability class where an AI system unintentionally reveals confidential data such as Personally Identifiable Information (PII), passwords, confidential files.

**[Severity assessment](reporting/index.md#severity-assessment):** The part of a finding report that translates technical findings into operational decisions by judging each finding's exploitability and potential impact.

**[Severity rating](reporting/index.md#severity-levels):** A qualitative composite score derived from combining impact scores and exploitability scores using the CVSS framework.

**[Single-turn](methodology/index.md#single-and-multi-turn-attacks):** A testing or interaction pattern involving a single prompt or query to an AI system.

**[Sociotechnical failures](introduction-and-getting-started.md#introduction):** Negative impacts that arise from the intersection of technology and society, particularly how human biases embedded in AI systems affect users.

**[Source code](reporting/index.md#sensitive-data-within-finding-reports):** The underlying programming instructions and logic that define how an AI system operates, which is classified as sensitive information.

**The State of Maryland's Responsible AI Policy: [https\://doit.maryland.gov/policies/ai/Pages/maryland-responsible-ai-policy.aspx](https://doit.maryland.gov/policies/ai/Pages/maryland-responsible-ai-policy.aspx)**

**The State of Maryland's Responsible AI Policy Implementation Guidance: [https\://doit.maryland.gov/policies/ai/Pages/maryland-responsible-ai-policy-implementation-guidance.aspx](https://doit.maryland.gov/policies/ai/Pages/maryland-responsible-ai-policy-implementation-guidance.aspx)**

**[Sunsetting / decommissioning](index.md#executive-summary):** The process of permanently retiring and removing an AI system from operation.

**[Unequal service](maryland/index.md#applying-vulnerability-classes-to-common-government-systems):** A sociotechnical failure where service quality varies across users from different demographics, such as giving lower-quality answers depending on someone's dialect, name, or neighborhood.

**[Vulnerability class / vulnerability](index.md#executive-summary):** A group of related security weaknesses based on their underlying root causes and behavior patterns
