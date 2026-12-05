---
title: "Overview"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/account-get-risklevel-introduction
fileName: account-get-risklevel-introduction
lang: en
section: "Guides and API references > Guides > Application Services > Account Kit > Access to User Information of a HUAWEI ID > Obtaining the Risk Level"
updated: "2026-12-02 11:49:23"
---
# Overview

When an app needs to obtain a user's risk level, it can use the user risk level retrieval capability provided by Account Kit to implement the following:

1. App sign-in risk control: When the app is signed in using a HUAWEI ID, the risk level of the HUAWEI ID can be obtained, enabling protection against high-risk accounts and enhancing the app security.
2. Marketing fraud prevention: During app marketing campaigns (for example, merchant's subsidies and coupon distribution), HUAWEI ID risk levels can be obtained to detect potential fraud. This safeguards marketing resources from abuse, minimizes financial losses due to security breaches, and ensures campaign effectiveness.

Account Kit provides the following risk levels:

| Risk Level | Description | Handling Suggestion |
| --- | --- | --- |
| 0 | No obvious risks detected. For example, a user legally registers an account and uses a Huawei phone properly, without engaging in abnormal activities such as performing batch operations, using automation tools, and farming accounts. | After confirming that no risks are present, allow the operation to proceed. |
| 1 | Low risk. Risks are detected and are rated as low risk after overall evaluation. | Perform simple verification (such as a verification code or SMS verification), or conduct a manual review. |
| 2 | Medium risk. Risks are detected and are rated as medium risk after overall evaluation. | Take appropriate measures based on the service scenario to mitigate potential harm. For example, for marketing campaigns, reduce the probability of receiving high-value rewards; for leaderboard campaigns, assign lower weights to votes of this type; for sign-in and registration, require secondary verification. |
| 3 | High risk. Risks are detected and are rated as high risk after overall evaluation. | Intercept the behavior. For example, for red packet campaigns, return no reward or the minimum-value red packet; for leaderboard campaigns, do not count votes; for sign-in or registration, require secondary verification; and for high-risk services, restrict the current operation if necessary. |
| 4 | Unknown risk. No clear risk level is currently available. | Make the final decision based on the account's historical behavior and the service scenario. |
