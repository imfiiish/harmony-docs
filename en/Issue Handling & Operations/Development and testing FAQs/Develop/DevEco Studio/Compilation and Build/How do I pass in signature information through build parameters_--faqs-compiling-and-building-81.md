---
title: "How do I pass in signature information through build parameters?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-81
fileName: faqs-compiling-and-building-81
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:38"
---
# How do I pass in signature information through build parameters?

For details about how to pass in signature information through build parameters, see [Preparing Files to Apply for Signature](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-command-line-building-app#section6103553181714).

To build an application on a pipeline, you can pass in signature parameters through the build command lines and obtain the command line build parameters when customizing a build task. However, you cannot modify the signature configuration through a custom task. To sign during compilation and packing, you can add a custom signing task and call the signing tool, which can replace the original singing process. For details, see [API Usage Examples](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-build-expanding-sample).
