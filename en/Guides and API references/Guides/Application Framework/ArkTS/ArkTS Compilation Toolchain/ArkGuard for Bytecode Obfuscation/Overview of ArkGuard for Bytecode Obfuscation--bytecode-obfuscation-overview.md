---
title: "Overview of ArkGuard for Bytecode Obfuscation"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/bytecode-obfuscation-overview
fileName: bytecode-obfuscation-overview
lang: en
section: "Guides and API references > Guides > Application Framework > ArkTS > ArkTS Compilation Toolchain > ArkGuard for Bytecode Obfuscation"
updated: "2026-12-02 11:50:09"
---
# Overview of ArkGuard for Bytecode Obfuscation

Starting from API version 20, ArkGuard provides basic bytecode obfuscation capabilities, which turn names such as function names, class names, and file names in the code into short, meaningless names, making it harder to guess their purposes by reading the code. Since identifier names are shortened, obfuscation can effectively reduce the package size.

**Applicable scenarios**: suitable for projects with high requirements for **security and anti-reverse engineering**, especially applications involving **sensitive business logic**, key algorithms, or proprietary interface implementations. It is recommended to enable it as needed in release builds.

This section describes how to use ArkGuard. It aims to assist you in efficiently applying obfuscation to your bytecode, thereby increasing its complexity and making reverse engineering more challenging.

Compared with source code obfuscation, bytecode obfuscation targets bytecode files.

- [ArkGuard Principles and Capabilities for Bytecode Obfuscation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/bytecode-obfuscation): describes the scope of obfuscation capabilities (including default obfuscation features), obfuscation process, usage of various obfuscate and keep options, and strategies for merging obfuscation rules. It also discusses the limitations of ArkGuard in different language environments.
- [Using ArkGuard for Bytecode Obfuscation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/bytecode-obfuscation-guide): offers step-by-step instructions on enabling bytecode obfuscation, setting custom obfuscation rules, and viewing obfuscation effects. It also explains how to perform stack trace deobfuscation in case of errors.
- [Package-specific Bytecode Obfuscation Recommendations](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/bytecode-obfuscation-practice): provides tailored obfuscation strategies for different package types, such as HAP, HAR, and HSP.
- [Common Issues with ArkGuard in Bytecode Obfuscation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/bytecode-obfuscation-questions): describes the [differences between bytecode obfuscation and source code obfuscation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/bytecode-obfuscation-questions#differences-between-bytecode-obfuscation-and-source-code-obfuscation), summarizes common issues encountered during obfuscation, along with troubleshooting methods and solutions for typical error cases. It aims to help you quickly identify and resolve problems that arise during obfuscation.
