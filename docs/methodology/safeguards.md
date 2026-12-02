## Safeguards for Red Teaming Sessions

Red teaming deliberately exposes AI systems to adversarial inputs and prompt injections that test boundaries. To ensure that red-teaming exercises do not inadvertently compromise state infrastructure or expose sensitive information, the AI Innovation Lab recommends and maintains the following guardrails around all sandbox environments during the red teaming process:  

| Safeguard | Technical Implementation | Safety & Operational Purpose |
| :---- | :---- | :---- |
| **Environment** | • Test in an isolated environment with no path to production data, real users, or live systems.<br>• Use test-only credentials not shared with production.<br>• Reset the environment and stored memory between sessions.  | Helps keep tests from affecting live users or carrying over between runs. |
| **Data** | • **Source material:** Keep the knowledge base (policy documents, forms, FAQs) as close to production as possible, ideally the same documents, indexing, and retrieval settings.<br>• **Personal data:** Use synthetic or mock profiles and records in place of real data, with similar structure and complexity.<br>• **Boundary:** Keep real personal data out of test stores and context windows. | Reduces the chance of real sensitive data leaking during red teaming attacks while still being able to properly test for accuracy errors. |
| **Network, messaging, & payloads** | • Block outbound internet access, or limit to an approved list<br>• Stub all external webhooks and API integration routes.<br>• Point test payloads at controlled endpoints  | Helps keep injected instructions from sending data or messages to real destinations.  |
| **Permissions** | • Point tools at isolated test databases or static API stubs.<br>• Mirror production’s permissions so findings reflect real behavior.  | Ensures a successful exploit cannot alter real records.  |
| **Resource Throttling & Cost Caps** | • Set per-request token caps and session timeouts.<br>• Set rate limits and billing alerts for testing accounts. | Reduces the chance of automated attack tools causing outages or runaway costs. |
| **Logs & evidence** | • Limit who can access raw session logs.<br>• Handle logs and reports per your agency’s existing information-handling rules. | Keeps test records from becoming a new source of exposure.  |

**Note:** Before starting probes, it’s important that the application developer implements the safeguards used during the test session. The red teamer should confirm that they are active and note any technical limitations of their testing.
