---
title: "What is the impact of atomic service development on the development cost and period? How do I design code reuse?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-technology-2
fileName: faqs-technology-2
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > FAQs > Technology"
updated: "2025-11-18 08:00:01"
---
# What is the impact of atomic service development on the development cost and period? How do I design code reuse?

Evaluation model of HarmonyOS code reuse and code amount:

Applet pages of top platforms in the industry: The applet pages are adapted to HarmonyOS code based on functions or features, and the pages need to be overridden. The workload is estimated based on the ratio of 1:0.7.

HarmonyOS app code: Atomic services can use only the atomic service API set. The app code needs to adapt to the code that invokes the non-atomic service API set. The workload is 30% of the code to be ported. The atomic service code can be directly reused by apps.
