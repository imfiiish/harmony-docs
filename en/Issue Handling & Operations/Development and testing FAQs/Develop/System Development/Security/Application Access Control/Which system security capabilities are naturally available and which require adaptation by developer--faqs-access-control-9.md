---
title: "Which system security capabilities are naturally available and which require adaptation by developers?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-access-control-9
fileName: faqs-access-control-9
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > System Development > Security > Application Access Control"
updated: "2026-05-15 01:46:50"
---
# Which system security capabilities are naturally available and which require adaptation by developers?

- System security capabilities requiring no adaptation: application sandbox isolation, permission management, application signature, code signature, application encryption, data classification labels, SELinux, capability, CFI, stack protection, secure boot, system OTA update security, kernel integrity protection, MAC randomization, security chip management framework, and TEE
- System security capabilities requiring adaptation: code obfuscation (enabled by default), EL1/EL2 file encryption, EL3/EL4 file encryption, DLP, password auto-fill, FIDO/IFAA, face authentication, distributed authentication, fingerprint authentication, PIN authentication, device risk query, real-name authentication, developer certificate request (debug and release certificates), provision profile request (optional), code security scanning, and release signature
- Review items to comply with: application compliance scanning and application permission review
