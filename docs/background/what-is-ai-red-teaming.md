## What Is AI Red Teaming?

AI red teaming is a structured approach to attacking your own AI applications to identify and fix weaknesses. By documenting and assessing the vulnerabilities and risks, a team can improve upon an application’s safety and effectiveness before and after it is deployed.[^2] While AI red teaming is not a certification or absolute guarantee of safety and security, the outputs of red teaming efforts are critical in making changes that harness the benefits of AI applications while placing the safety of users first.

While AI comes with its own set of capabilities and challenges, the spirit of a proper DevSecOps cycle[^3] remains the same as in traditional software development. This playbook encourages an iterative approach to AI red teaming that focuses on testing an AI application throughout its lifespan, rather than creating a single, burdensome layer of testing before deployment. AI applications are rarely 100% clean of any vulnerabilities, and AI red teaming should be approached with the mindset of fixing critical vulnerabilities first, while addressing smaller vulnerabilities as routine fixes while an application is in production (instead of blocking an application from serving users). This approach gives confidence that each AI application behaves as intended, both inside its testing environment and through its intended use.

**Note:** this playbook does not focus on frontier model risks that the term “AI safety” often refers to. The guidance below is focused on system-based AI red teaming in a government context, which entails testing out the guardrails and other applications built on top of the frontier models themselves[^4]. Rather than identifying frontier risks, this playbook details specific procedures to identify and patch risks from AI applications in a given context.

[^2]:  [GenAI Red Teaming Guide \- OWASP Gen AI Security Project](https://genai.owasp.org/resource/genai-red-teaming-manual-version-1-0/)

[^3]:  [What is DevSecOps?](https://www.redhat.com/en/topics/devops/what-is-devsecops)

[^4]:  [Systematizing the Reporting of AI Red-Teaming \| Center for Security and Emerging Technology](https://cset.georgetown.edu/publication/systematizing-the-reporting-of-ai-red-teaming/?utm_source=Center+for+Security+and+Emerging+Technology&utm_campaign=f1caa1a6e7-China%E2%80%99s+Embodied+AI_COPY_01&utm_medium=email&utm_term=0_fcbacf8c3e-f1caa1a6e7-446441969)
