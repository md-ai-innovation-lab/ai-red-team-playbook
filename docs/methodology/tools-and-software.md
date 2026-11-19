## Tools and Software

Once a red team establishes a threat model, software frameworks help operationalize those risk scenarios into automated, repeatable test cases. Software tools enable teams to rapidly run baseline attack sweeps and probe for complex attacks in a repeatable way (similar to running unit tests for a software application). The table below outlines some key open-source tools that can red team against common vulnerability classes[^9].

| Tool | Target Vulnerability Classes | Good Starting Point For |
| :---- | :---- | :---- |
| PyRIT[^10] | Prompt injection & jailbreak resistance (especially multi-turn); sensitive data exposure  | Running multi-turn attacks, such as gradual escalation, against a chatbot or assistant; human-led testing with tracked findings.  |
| Garak[^11] | Prompt injection & jailbreak resistance; sensitive data exposure; accuracy  | Running a quick baseline sweep of known weaknesses before deeper, application-specific testing.  |
| Promptfoo[^12] | Sensitive data exposure; demographic bias; prompt injection & jailbreak resistance  | Running tests that are repeatable whenever a prompt or model changes, including paired demographic prompts.  |

While each tool has its strengths, it is not necessary for a red team to use multiple tools for a given session. Instead, the Innovation Lab recommends that red teams use a framework to create a baseline repository that can be forked and customized for red teaming specific applications. The Innovation Lab has developed an open-source [repository](https://github.com/manaskhatore-md/red-team-starter-pack) that is tailored to government-specific AI applications and can be adapted and contributed to by red teams.

[^9]:  [AI Red-Teaming Design: Threat Models and Tools \| Center for Security and Emerging Technology](https://cset.georgetown.edu/article/ai-red-teaming-design-threat-models-and-tools/)

[^10]:  [Python Risk Identification Tool \- PyRIT Documentation](https://microsoft.github.io/PyRIT/1.1.0/)

[^11]:  [Garak](https://garak.ai/)

[^12]:  [Promptfoo](https://www.promptfoo.dev/)
