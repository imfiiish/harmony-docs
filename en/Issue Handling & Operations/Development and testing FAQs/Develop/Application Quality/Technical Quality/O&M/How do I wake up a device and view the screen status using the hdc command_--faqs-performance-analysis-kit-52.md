---
title: "How do I wake up a device and view the screen status using the hdc command?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-performance-analysis-kit-52
fileName: faqs-performance-analysis-kit-52
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Quality > Technical Quality > O&M"
updated: "2026-05-15 01:46:57"
---
# How do I wake up a device and view the screen status using the hdc command?

Use **hdc shell power-shell wakeup** to wake up the device.

Use **hdc shell hidumper -s 3301 -a** to view the screen status.

To obtain the IMEI of a mobile phone, run **hdc target boot bootloader** to enter fastboot and run **fastboot oem get-psid**.
