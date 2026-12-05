---
title: "What should I do if the error message 'ERROR: build-profile.json5 file not found' is displayed?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/faqs-toolkit-build-profile-not-found
fileName: faqs-toolkit-build-profile-not-found
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > FAQs > ASCF Toolkit"
updated: "2026-11-19 02:50:14"
---
# What should I do if the error message "ERROR: build-profile.json5 file not found" is displayed?

**Symptom**

The error message "ERROR: build-profile.json5 file not found." is displayed when the CLI conversion tool is used.

**Solution**

Solution 1: Ensure that the path specified in the compilation command is the root path of the ASCF template project.

Solution 2: Ensure that the root directory of the ASCF template project contains the **build-profile.json5** file. If the file is damaged, create an ASCF template project and replace the **ascf_src** directory.
