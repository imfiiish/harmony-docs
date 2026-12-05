---
title: "Environment Setup"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cannkit-environment-preparation
fileName: cannkit-environment-preparation
lang: en
section: "Guides and API references > Guides > AI > CANN Kit > Custom Operator Development > Ascend C Operator Development"
updated: "2026-12-02 11:46:43"
---
# Environment Setup

Before preparing the environment, learn about the following basic concepts to better understand subsequent operations.

- Development environment: environment for compiling development code.
- Operating environment: Linux environment for running operators, and inference programs. The operating environment must be connected to a device with a Kirin AI processor, such as a mobile phone or tablet.
- Co-deployment of the development environment and operating environment: Code running and development are performed on the same device equipped with a Kirin AI processor.
- Separate deployment of the development environment and operating environment: Code running are performed on a device equipped with a Kirin AI processor, whereas code development and compilation are performed on another device.
  The development and operating environment must meet the following requirements:
  - The Ubuntu version must be 22.04 or later, the Ubuntu architecture must be x86_64, the Python version must be 3.7 or later, and the GCC/G++ version must be 7.3.0 or later.
  - For details about device connection and debugging, see [hdc](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hdc).

Before developing a custom operator, complete the environment setup by referring to [Environment Setup](https://gitcode.com/cann/cann-recipes-harmony-infer/blob/master/docs/quick_install.md).
