## Before Deployment

A red teaming report will almost always contain findings, but that does not mean that the application is not ready to go to production. The goal of a red team report is to identify the most pressing findings and suggest next steps to application developers that work with their release schedule, instead of forcing developers to fix every single finding before an application can be released. While having confidence that AI applications are safe is important, it’s also important to recognize that AI applications are not bulletproof and postponing deployment to address every possible vulnerability is itself a risk. Once developers have fixed the most pressing findings, the Innovation Lab recommends an iterative approach to development in which lower-risk findings can be tracked and worked on while an application is in production.

When determining remediations from a report, the decision owner should decide the following (with input from the application developer and red teamer):

* **Is there a non-fix option that reduces the risk enough?** Human review, limiting the system to staff, turning off specific actions, or a clear note to users can all help.  
* **Can the system launch in a limited way?** A smaller audience or a narrower set of tasks can reduce exposure while the application developers learn about real use patterns.
* **How will we know if the issue shows up in real use?** Adding the finding to ongoing tests and monitoring turns an accepted risk into one that is being watched.
