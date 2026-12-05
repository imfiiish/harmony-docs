---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-overview
fileName: arkts-overview
lang: en
section: "Guides and API references > Guides > Application Framework > ArkTS"
updated: "2026-12-02 11:49:42"
---
# About This Kit

ArkTS is the official high-level language for HarmonyOS application development.

Built on the [TypeScript](https://www.typescriptlang.org/) (TS) ecosystem, ArkTS extends its functionality while maintaining the basic style of TS. It enhances static check and analysis during development through standardized definitions, improving code robustness and achieving better program execution stability and performance. For details about the differences compared with standard TS, see [TypeScript to ArkTS Cookbook](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/typescript-to-arkts-migration-guide). ArkTS also supports efficient interoperability with TS/JavaScript (JS).

The ArkTS basic class library and container class library enhance the basic capabilities of the language, providing features such as the [high-precision math library Decimal](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-arkts-decimal), [Buffer and FastBuffer](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/buffer), [XML Overview](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/xml-overview), and various container libraries, helping developers simplify development and improve efficiency.

To address the limited concurrency support in TS/JS, ArkTS enhances concurrency programming APIs and capabilities. It provides two concurrency APIs, [TaskPool](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/taskpool-introduction) and [Worker](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/worker-introduction). In addition, ArkTS introduces the concept of Sendable to support object reference passing between concurrent instances, improving communication performance of ArkTS objects in concurrent environments.

ArkCompiler supports the compilation and execution of ArkTS, TS, and JS. Currently, it is divided into two main parts: the ArkTS compilation toolchain and the ArkTS runtime. The ArkTS compilation toolchain is responsible for compiling high-level languages into Ark bytecode files (*.abc), whereas the ArkTS runtime runs the bytecode files on the device side to execute the program logic.

In the future, ArkTS will continue to evolve based on application development and runtime requirements, gradually introducing more features such as enhanced concurrency capabilities, enhanced system types, and distributed development paradigms.
