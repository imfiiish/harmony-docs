---
title: "Overview of the ArkTS Compilation Toolchain"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/compilation-tool-chain-overview
fileName: compilation-tool-chain-overview
lang: en
section: "Guides and API references > Guides > Application Framework > ArkTS > ArkTS Compilation Toolchain"
updated: "2026-12-02 11:49:48"
---
# Overview of the ArkTS Compilation Toolchain

The ArkTS SDK provides a comprehensive toolchain for compiling ArkTS applications. Integrated with the [Hvigor](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor) task orchestration tool, this toolchain compiles ArkTS/TS/JS source code into Ark bytecode files (*.abc).

During compilation, the toolchain first performs syntax transformation, including syntax checking and UI transformation. To ensure source code security, it uses [ArkGuard](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/source-obfuscation) for source code obfuscation. Before the bytecode is written to disk, the toolchain checks whether [custom bytecode modifications](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/customize-bytecode-during-compilation) are required. If modifications are required, custom modification code is loaded and executed. After generating the bytecode file, the [Disassembler](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/tool-disassembler) tool is used to inspect the file content. For details about the bytecode, see [Ark Bytecode File Format](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-bytecode-file-format).

The ArkTS compiler toolchain currently provides the following features:

1. Syntax check: checks whether the ArkTS/TS syntax is correct.
2. UI transformation: converts UI declarative paradigm syntax to standard TS syntax.
3. Source code obfuscation: uses the ArkGuard tool to obfuscate the source code. You can enable this feature based on service requirements.
4. Bytecode compilation: The Ark compiler generates Ark bytecode files (*.abc).
5. Custom bytecode modification: provides an entry for you to modify bytecode before it is written to disk.
6. Disassembly: uses the Disassembler tool to convert bytecode into human-readable assembly instructions.

The following figure shows how the ArkTS compilation toolchain builds a HAP.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/82/v3/IhIQWVTjTRi2KqB_2cv4dQ/en-us_image_0000002828668507.png?HW-CC-KV=V1&HW-CC-Date=20261205T130415Z&HW-CC-Expire=31536000000&HW-CC-Sign=6217E71A69CE5C50787933D13BB6477550D129F073AB9723114B4FA278581008)
