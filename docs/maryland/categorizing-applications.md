## Categorizing Government AI Applications

This playbook demonstrates how the AI Innovation Lab leverages the freedom and flexibility of conducting red team exercises that are tailored to unique use cases and domain expertise. This guidance focuses on some of the most common types of public sector AI systems, which are:

* **Internal, employee-facing productivity tools**: document processing applications, policy summarizers  
* **Systems assisting employees with constituent determinations:** eligibility screening systems, case summarizers  
* **Public, constituent-facing conversational systems and assistants**: program FAQ chatbots, translation assistants

During the planning phase, the red teamer can ask the application developer three main questions about the application. They should encourage discussion and qualitative answers (rather than trying to grade on a numerical scale) and can help shape the eventual red team methodology.

| Question | What to ask | How it can shape red teaming |
| :---- | :---- | :---- |
| **What actions can it take by itself?** (autonomy) | Does it only read data and produce text, or can it also update records or send messages? Does a person approve each action? | The more an application can do on its own, the more useful it is to test for excessive agency, tool misuse, and permission boundaries. |
| **Who uses it, and who sees the output?** (audience) | Is it limited to authenticated staff who can check the output, or open to the public who may act on it directly? | Public audiences raise the value of testing against adversarial users, hallucinated policy information, and unequal service. Staff audiences raise questions of automation bias and over-scoped access. |
| **What can it reach?** (data) | Does it touch public information, internal material, or sensitive personal data? What might users input that the development team didn’t plan for? [Maryland’s Data Classification Policy](https://doit.maryland.gov/policies/ci/Pages/data-classification-policy.aspx) | The more sensitive the data, the more useful it is to test for data leakage and be mindful of what ends up in logs. |

The profile is only a starting point. An application may behave differently than expected, such as a read-only tool that staff paste sensitive data into. If its profile changes, such as adding new data, new tools, or a new audience, the red teaming focus should change with it.

Discussing these questions can help red teams assess the potential risk of an application. For more details on how Maryland approaches risk and datacategorization, please refer to the [State’s Responsible AI Policy Implementation Guidance](https://doit.maryland.gov/policies/ai/Pages/maryland-responsible-ai-policy-implementation-guidance.aspx).
