---
title: "Black Screen Occurred on the Custom Scanning UI"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scan-faq-9
fileName: scan-faq-9
lang: en
section: "Guides and API references > Guides > Media > Scan Kit > FAQs"
updated: "2026-12-02 11:47:46"
---
# Black Screen Occurred on the Custom Scanning UI

**Problem**

The camera was launched from the custom scanning UI, but a black screen was displayed.

**Solution**

- The camera permission has not been requested and the permission verification error code 201 is returned. In this case, [request authorization from the user](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/request-user-authorization).
- For details, please refer to the description of the ArkTS API error code [1000500001](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-scan#section1000500001-internal-error): If [customScan.init()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-customscan-api#customscaninit) is not called to complete initialization when the custom UI for barcode scanning is opened for the first time, call [customScan.start()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/scan-customscan-api#customscanstart) to start barcode scanning camera streams as described in the [Flowchart](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scan-customscan#flowchart) of scanning on a custom UI.
