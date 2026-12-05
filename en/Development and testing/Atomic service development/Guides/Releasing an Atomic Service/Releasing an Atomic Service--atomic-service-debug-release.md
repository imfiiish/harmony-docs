---
title: "Releasing an Atomic Service"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/atomic-service-debug-release
fileName: atomic-service-debug-release
lang: en
section: "Development and testing > Atomic service development > Guides > Releasing an Atomic Service"
updated: "2026-11-19 02:50:07"
---
# Releasing an Atomic Service

The basic process of releasing an atomic service is as follows:

1. Get familiar with atomic service review guidelines and complete self-check before release.
2. Package the version to release.
3. Complete atomic service filing.
4. Release the atomic service.

- When releasing an atomic service, you can set whether to encrypt the distributed software package. Because atomic service packages are small in size, enabling encryption introduces a decryption overhead during startup that can significantly impact launch speed. To ensure a rapid startup, encryption is not recommended unless you have specific security requirements.
- A compressed single package must not exceed 2 MB, and the total package size must not exceed 10 MB. Therefore, you need to optimize the package size prior to release. Note that there is no size limit for the debug package.
- The package is compressed during the build process of the atomic service. Please refer to the size verification results of the final packaged or uploaded atomic service package.
- The platform verifies whether the package size meets the release requirements during the release build process. Ensure that the compressed size of any HAP or HSP (including its dependent packages) does not exceed 2 MB.
