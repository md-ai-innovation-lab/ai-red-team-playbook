### Decommissioning Components

Decommissioning an AI application means more than turning the system off or removing it from user access. Each part of an AI application needs its own decision: keep, archive, transfer, or delete. The Innovation Lab suggests developers to think through the following areas if an application warrants decommissioning:

* **People who rely on it:** Look at usage logs to see who uses the system, for what, and when (including non-English speakers and off-hours use). Arrange alternative channels, such as phone lines, forms, or in-person options, and post clear notices before access ends.  
* **Records worth keeping:** Archive materials that document how the system was tested and run, such as red-team reports, test cases, finding and incident records, system prompts, and guardrail configurations.  
* **Data to remove.** Sensitive information in logs, training data, and knowledge bases may need to be removed and should be consulted with compliance or legal teams.  
* **Standard software decommissioning steps:** Retiring an AI application also involves ordinary software shutdown tasks, such as removing user-facing interfaces, revoking credentials and service accounts, and confirming traffic has stopped. Follow your agency’s existing decommissioning process for these, and cover AI-specific components like model API keys and connections to knowledge bases.  
* **Sign-off and record.** The decision owner signs off on the reason why the application was decommissioned and when each step was completed. The red teamer verifies that the application has been decommissioned properly.

