---
title: "What is the purpose of the .har file generated after an HSP is compiled?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-package-structure-33
fileName: faqs-package-structure-33
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Application Package Structure"
updated: "2026-05-15 01:46:34"
---
# What is the purpose of the .har file generated after an HSP is compiled?

After an HSP is compiled, .hsp and .har files are generated. The .hsp file is used for installation, while the .har file only exposes the APIs and does not contain the actual implementation.

The header files for the methods exported from the HSP are located in the .har file, while their implementations are in the .hsp file.
