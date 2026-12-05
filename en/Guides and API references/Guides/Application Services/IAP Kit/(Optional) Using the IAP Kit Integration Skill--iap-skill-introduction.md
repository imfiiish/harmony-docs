---
title: "(Optional) Using the IAP Kit Integration Skill"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/iap-skill-introduction
fileName: iap-skill-introduction
lang: en
section: "Guides and API references > Guides > Application Services > IAP Kit"
updated: "2026-12-02 11:48:17"
---
# (Optional) Using the IAP Kit Integration Skill

The IAP Kit integration skill converts document reading into task list execution by leveraging the standard process and key checkpoints outlined in the IAP Kit documentation, helping you quickly integrate the IAP service.

By integrating the skill, you can obtain the following benefits:

- Standard access path: The complete purchase process of four types of products is provided, from environment detection to product distribution.
- Security assurance: JWS signature verification, prevention of repeated deliveries, and product reclamation are supported.
- Stability assurance: Missing transaction prevention mechanism and key event notification processing are supported.
- Troubleshooting and efficiency improvement: Common error code locating and solutions are provided to reduce the debugging time.

#### Capability Coverage

Currently, the following capabilities are supported:

- Complete implementation solution for four types of products from the client to the server.
- JWS signature verification and prevention mechanism for repeated delivery.
- Missing transaction query and recovery mechanism.
- Key event notification processing (such as DID_NEW_TRANSACTION and REVOKE).

#### How to Use

[Download the skill](https://gitcode.com/HarmonyOS_Samples/iapkit-sample-serverdemo/tree/Java/harmonyos-iap-integration), and copy the downloaded skill folder to the **skills** directory of the AI coding tool (the specifications vary according to the tool). Then, the tool can automatically or on-demand use the skill in the conversation.

#### Triggering the Skill in the Tool

The following keywords are more likely to trigger the skill in a conversation:

```
HarmonyOS IAP / in-app payment / in-app purchase / IAP Kit integration
```

You can also ask the following questions to forcibly trigger the skill:

Use the "harmonyos-iap-integration" skill to integrate the IAP service.

#### Important Notes

- Private keys must not appear in clients, logs, or public repositories.
- Callback idempotence and pressure test verification must be performed before production rollout.

#### Declaration

To protect the legitimate rights and interests of both the platform and developers, the following statement is hereby made:

1. Code generation responsibility: The platform does not guarantee the correctness and security of the generated code. To use the code automatically generated using this skill document, developers must review and test the code and ensure its applicability and accuracy. Developers shall assume full responsibility for any direct or indirect losses caused by code errors, incompatibility, or improper use, including but not limited to economic losses, data loss, and system failures.
2. Platform disclaimer: Developers shall select legal and compliant AI tools and strictly comply with the copyright regulations and usage guidelines of the selected AI tools. The platform is not liable for any issues arising from the use of code generated based on this skill document, including but not limited to legal disputes, third-party claims, and system running exceptions.
3. Prerequisites: Before using this skill document, developers shall fully understand and accept the associated risks. It is recommended that developers perform thorough testing and verification before official rollout.
4. Compliance notice: Developers shall ensure that their use complies with relevant laws, regulations, and industry standards. The platform does not guarantee or review the legality of developers' actions.
5. Copyright notice: The copyright of this skill document belongs to the platform. Developers shall not tamper with, disseminate, resell, or lease this document, nor use it for purposes unrelated to integrating IAP Kit. If developers engage in the aforementioned prohibited behaviors, the platform reserves the right to pursue legal action.
