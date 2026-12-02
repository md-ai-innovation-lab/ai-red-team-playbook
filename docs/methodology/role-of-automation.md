## The Role of Automation

Much of the methodology discussed above (generating synthetic data, creating multi-turn attacks) are processes that can be automated and repeated by AI. This raises the question about the role that AI plays in not only creating attacks, but evaluating the results of a red teaming session.

LLM-as-a-judge is a methodology that uses a second AI model to judge the outputs of the AI system you are trying to evaluate[^15]. Once the target AI application has given responses to a series of red-teaming prompts, those outputs will then be given to the judge model to evaluate them against some sort of rubric (instead of just instructing it to score a response without any parameters). There are several types of LLM-as-a-judge workflows that differ based on the intended purpose and rubric they use, including:

* **Reference-based evaluation**: Judge model compares the application’s output against a source document or ground truth; useful for detecting errors caused by database misconfiguration or hallucinations  
* **Criteria-based scoring**: Judge model scores a single output against a human-created rubric with defined dimensions (accuracy, helpfulness, etc.); outputs can be pass/fail or a numerical score on a scale  
* **Pairwise comparison**: Judge model sees two different outputs and selects which is better according to specific criteria or ground truth; useful for attacks based on demographic bias

Automating processes is helpful for building a red team’s capacity to perform and assess attacks on scale. However, it should **not** be treated as a replacement for human involvement in the red teaming process, both when creating attacks and judging outputs. Humans possess subject matter expertise and cultural competence that cannot always be automated, especially when it comes to creating and assessing attacks that deal with complex policy and lived experiences of different demographics. Removing humans completely from the red teaming process makes red teaming no longer a socio-technical process.

[Legi-Assist](https://ai.maryland.gov/ai-maryland/ai-case-studies/legi-assist), a tool that generates plain-language summaries of Maryland legislation, is a good example of the value of human involvement. Users noticed that summaries of very short bills were sometimes three to four times longer than the bills themselves, which defeats the purpose of a summary. The automated judge missed this because it weighed factual accuracy and plain language heavily, and these summaries met both standards; they were just far too long. Findings like these can become new rubric criteria, so that automated and human reviewers catch them in later runs.

Red teams can ask the following questions to assess how automated and human-led processes work together during red team sessions:

* What attacks require specialized knowledge that cannot be easily automated?  
* Has the red teamer read a random sample of the automated scoring (e.g., produced by LLM-as-a-judge) and agreed with it?
* Does the rubric measure what the team actually cares about and what matters for a specific application? Was the rubric created and verified by a subject matter expert?
* How will a problem or vulnerability that a judge model failed to flag be incorporated into a future rubric?

[^15]:  [LLM-as-a-Judge \- Langfuse](https://langfuse.com/docs/evaluation/evaluation-methods/llm-as-a-judge)
