---
title: "What should I do if a page opened through a sheet is covered by it?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkui-464
fileName: faqs-arkui-464
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > UI Framework > ArkUI"
updated: "2026-05-15 01:47:10"
---
# What should I do if a page opened through a sheet is covered by it?

**Question**

When the **NavPathStack** and **NavDestination** combination solution is used in the routing framework, Page A opens a sheet W via **bindSheet**. Then, in sheet W, clicking a button opens Page B, and at this point, it is found that Page B opens below sheet W. What should I do to ensure that the new page is not covered by the sheet?

**Solution**

By default, the sheet is displayed on the top of the current UIContext, on top of all pages. You can set the [mode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#sheetmode12) attribute in [SheetOptions](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-universal-attributes-sheet-transition#sheetoptions) of the sheet to make the opened page cover the sheet.
