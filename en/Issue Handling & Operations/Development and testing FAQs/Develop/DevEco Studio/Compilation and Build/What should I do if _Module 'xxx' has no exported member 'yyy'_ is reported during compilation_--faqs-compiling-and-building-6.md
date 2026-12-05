---
title: "What should I do if 'Module 'xxx' has no exported member 'yyy'' is reported during compilation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-compiling-and-building-6
fileName: faqs-compiling-and-building-6
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Compilation and Build"
updated: "2026-05-15 01:46:24"
---
# What should I do if "Module 'xxx' has no exported member 'yyy'" is reported during compilation?

**Symptom**

The stage model project fails to be compiled and built. "Module 'xxx' has no exported member 'yyy'" is reported, where the **yyy** symbol is exported from the **x.js** file using **export * from 'x.js'** syntax.

**Solution**

During compilation and build of the stage model project, the syntax of the .js file is not checked. Therefore, when using **export * from 'x.js'** to export symbols, the error message "Module 'xxx' has no exported member 'yyy'" is displayed.

Try the following methods:

- Method 1 (recommended): Use syntax to explicitly re-export symbols from the x.js file.
  export { yyy } from 'x.js'

- Method 2: Create a .d.ts file of the specific x.js file and do not specify the file name extension during reference.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/Nf10pNBbQyibxv5HrVRhUw/en-us_image_0000002229758485.png?HW-CC-KV=V1&HW-CC-Date=20261205T130721Z&HW-CC-Expire=31536000000&HW-CC-Sign=EEF4F7CF9C611DA5717467B4015296FEEE3A694ECCC36B902F8E9276B428D94D)
