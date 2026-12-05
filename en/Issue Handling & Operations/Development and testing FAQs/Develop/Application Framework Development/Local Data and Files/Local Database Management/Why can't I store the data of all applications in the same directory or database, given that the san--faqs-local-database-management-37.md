---
title: "Why can't I store the data of all applications in the same directory or database, given that the sandbox mechanism used in HarmonyOS isolates application data and allows access only from its own application?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-database-management-37
fileName: faqs-local-database-management-37
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local Database Management"
updated: "2026-05-15 01:46:58"
---
# Why can't I store the data of all applications in the same directory or database, given that the sandbox mechanism used in HarmonyOS isolates application data and allows access only from its own application?

- Storing all the application data in the same directory or database poses security risks if the data of an application in the directory or database is stolen by an attacker.
- It may also threaten user privacy because the attacker can easily access all of the user's data.
- Moreover, accesses to the application data in the same directory may cause data contention and affect system performance.
