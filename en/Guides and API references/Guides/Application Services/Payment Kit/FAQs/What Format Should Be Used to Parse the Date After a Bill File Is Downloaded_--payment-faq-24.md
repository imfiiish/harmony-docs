---
title: "What Format Should Be Used to Parse the Date After a Bill File Is Downloaded?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-faq-24
fileName: payment-faq-24
lang: en
section: "Guides and API references > Guides > Application Services > Payment Kit > FAQs"
updated: "2026-12-02 11:49:22"
---
# What Format Should Be Used to Parse the Date After a Bill File Is Downloaded?

1. You are advised not to use the Excel file format for parsing. After an Excel file is opened, it may be formatted by default. As a result, the date format in cells is displayed as yyyy/MM/dd HH:mm. After you double-click a cell, the date format is displayed as yyyy/MM/dd HH:mm:ss, which cannot be parsed. Date in the yyyy/MM/dd HH:mm format can be parsed.
2. You are advised to use the CSV file format and the yyyy/MM/dd HH:mm:ss time format for parsing.
