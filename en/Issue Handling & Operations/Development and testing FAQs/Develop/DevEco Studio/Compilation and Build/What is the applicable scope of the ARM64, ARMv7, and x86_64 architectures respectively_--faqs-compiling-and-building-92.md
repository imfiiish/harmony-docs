---
title: "What is the applicable scope of the ARM64, ARMv7, and x86_64 architectures respectively?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-92
fileName: faqs-compiling-and-building-92
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:38"
---
# What is the applicable scope of the ARM64, ARMv7, and x86_64 architectures respectively?

**Symptom**

The created Native C++ project supports three architectures by default: ARM64, ARMv7, and x86_64. What are the applicable scopes of these architectures?

In the DevEco Studio 3.1.1 release, the Emulator supports only ARM64.

In the DevEco Studio Next Preview1, the Next real device supports only ARM64.

Are there ARMv7 and x86_64 SDKs? In which scenarios are these two architectures used?

**Solution**

ARM64: 64-bit ARM architecture, which is applicable to modern mobile devices and embedded systems, such as smartphones, tablets, and IoT devices.

ARMv7: 32-bit ARM architecture, which is applicable to early mobile devices and low-power IoT devices.

x86_64: 64-bit x86 architecture, which is applicable to desktop computers, servers, and VMs based on x86 processors. You do not need to provide the ARMv7 and x86_64 versions.
