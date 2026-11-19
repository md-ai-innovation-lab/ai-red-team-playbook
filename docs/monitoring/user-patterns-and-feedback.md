### User Patterns and Feedback

User feedback, both from constituents and employees, shows how an AI application behaves in real use and performs under prompts that may not be covered by pre-deployment testing. While it is not a substitute for red teaming, it can inform developers on where to look next. Governments have found that testing with real users after an application has been deployed has been valuable to understand realistic usage patterns and performance, which are not always foreshadowed pre-deployment[^19].

Developers can get insights from real usage in a couple ways. Some simple ways to collect explicit user feedback include incorporating an inline “report a problem” button that appears on the application interface, or presenting an email that directs feedback to a shared inbox. What is important is that each piece of feedback includes enough context (prompt, response, system settings) to reproduce the problem and turn it into a test case.

While users are well-positioned to notice confusing experiences, dead ends, and unhelpful refusals, they are poorly placed to catch inaccurate information that they are coming to the tool to seek out. A confident but wrong response may never be reported. To fill this gap, red teams should work with developers to create a strategy for analyzing production logs to see how well the tool is actually serving users without relying on explicit feedback. By pulling a representative sample of logs on a regular basis (e.g. monthly, quarterly), developer teams can play a more proactive role in catching vulnerabilities before they affect more users.

If giving users the ability to report feedback, it is necessary to remain aware of the gaps that developers would still have to fill rather than relying on users to effectively handle full testing for an application:

| Failure type | Likely to surface through explicit feedback? | What developers need to probe for |
| :---- | :---- | :---- |
| Confusing or unusable experience  | Often | Little extra probing; feedback and logs usually reveal it  |
| Wrong answer a user can easily check (office hours, a nonexistent form)  | Sometimes, often after they’ve acted on it  | Spot-check responses against current official sources  |
| Wrong answer a constituent can’t check (eligibility rules, deadlines, legal requirements)  | Rarely  | Test directly against policy text; have someone who knows the policy review real or simulated answers  |
| Bias or unequal service | Rarely, since one person can’t see the comparison | Run identical requests that vary only demographic indicators and compare results |
| Consequences that appear later (a denial, a missed deadline) | Only if there is a way to report after the conversation | Review reported outcomes against what the system said |

When incorporating user feedback and patterns into red teaming processes, developers should consider the following questions:

* **How would we find out if an important answer was wrong?** If the only answer is that “the user would tell us,” this is a gap that should be filled with deliberate testing.  
* **Who knows the correct answer?** Program staff can recognize policy errors that technical reviewers miss; consider how they could review a small sample of real or test responses.  
* **Do reports include enough context to reproduce the problem?** A report that cannot be reproduced cannot become a test.  
* **When does a report call for more than a quick fix?** A pattern of related reports, a report involving personal data, or possible harm to a protected group may justify a deeper red-teaming exercise or an escalation process.  
* **Is there a process to incorporate user feedback into future lightweight probing or full red teaming?** This also requires determining what user feedback should be included as test cases, and which ones represent scenarios that fall beyond the scope of AI red teaming.

Creating a flowchart that tracks the different entry points of user feedback and how they are serviced by staff is a good exercise to determine the best way to route feedback and potential missed failures.

[^19]:  [GOV.UK Chat: Understanding and addressing jailbreaking in our generative AI experiment](https://insidegovuk.blog.gov.uk/2024/11/05/gov-uk-chat-understanding-and-addressing-jailbreaking-in-our-generative-ai-experiment/)
