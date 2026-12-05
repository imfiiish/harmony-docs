---
title: "Is dependency transfer supported? For example, can a HAP call the APIs provided by HAR B if it depends on HAR A, which in turn depends on HAR B?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-package-structure-17
fileName: faqs-package-structure-17
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Package Structure"
updated: "2026-05-15 01:46:28"
---
# Is dependency transfer supported? For example, can a HAP call the APIs provided by HAR B if it depends on HAR A, which in turn depends on HAR B?

Dependency transfer is not supported.

The versions of indirect dependencies are uncontrollable. If the code uses a specific version of an indirect dependency, the version of the dependency installed at different times may be inconsistent, which can lead to unexpected errors during program execution.

For example, consider this dependency relationship: project -> A (1.0.0) -> B (^1.0.0) -> C (latest).

Only A is declared in dependencies, but B and C are imported to the project. The versions of B and C are uncontrollable. If the developer of C releases a 2.0.0 version, it may be installed the next time dependencies are installed. This could lead to issues, such as errors occurring without any code changes or inconsistent behavior across builds on different PCs at different times.

To address the issue of ghost dependencies, ohpm uses a special storage structure that technically restricts references to indirect dependencies. In the preceding example, this means that the code can only reference A, and referencing B or C would result in compile errors, prompting the user to modify the dependency configuration.
