---
title: "What should I do if a web page is zoomed out when the vh unit is used for page adaptation?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-arkweb-99
fileName: faqs-arkweb-99
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Web Framework > Web Development (ArkWeb)"
updated: "2026-05-15 01:47:03"
---
# What should I do if a web page is zoomed out when the vh unit is used for page adaptation?

**Symptom**

When the vh unit is used for web page adaptation on the frontend page loaded by ArkWeb, the page is abnormally zoomed out.

**Possible Causes**

Currently, the ArkWeb component determines whether the **viewport** parameter of the **meta** tag on the frontend HTML page is enabled or disabled based on whether **User-Agent** contains the **Mobile** field. If **User-Agent** does not contain the **Mobile** field, the **viewport** parameter in the **meta** tag is disabled by default. As a result, the web page may be abnormal, affecting the page layout.

**Solution**

- If User-Agent is not set, the viewport parameter in the meta tag is enabled by default on non-PC devices, and the web page can be properly displayed using the vh unit for adaptation.
- If User-Agent does not contain the Mobile field, the viewport parameter in the meta tag is disabled by default. In this case, you need to manually add the Mobile field or explicitly set the metaViewport parameter to true to enable the viewport parameter.

Reference

[metaViewport](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-basic-components-web-attributes#metaviewport12)

[Developing User-Agent](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/web-default-useragent#default-user-agent-structure)
