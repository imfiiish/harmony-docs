---
title: "What are the impacts on an application when developing non-UI features using TypeScript instead of ETS in terms of memory, CPU, and hap size?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-ability-98
fileName: faqs-ability-98
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Framework > Ability"
updated: "2026-05-15 01:47:01"
---
# What are the impacts on an application when developing non-UI features using TypeScript instead of ETS in terms of memory, CPU, and hap size?

The basic libraries can be developed using TypeScript. However, since TypeScript files cannot reference ETS files, using TypeScript restricts access to system capabilities.

ArkTS enhances static check and analysis through its specifications, enabling the detection of more errors during the development phase. This improves program stability and optimizes runtime performance. Using ETS can further enhance performance.
