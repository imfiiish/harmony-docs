---
title: "What should I do if an error occurs when EventChannel is used for communication during page startup using the has.navigateTo API?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/faqs-runtime-eventchannel-issue
fileName: faqs-runtime-eventchannel-issue
lang: en
section: "Development and testing > Atomic service development > Guides > Developing an Atomic Service with ASCF > FAQs > ASCF Runtime"
updated: "2026-11-19 02:50:16"
---
# What should I do if an error occurs when EventChannel is used for communication during page startup using the has.navigateTo API?

**Symptom**

When the [has.navigateTo](https://developer.huawei.com/consumer/en/doc/atomic-references/apis-router#hasnavigateto) API is used to start a new page, the two pages cannot communicate with each other through [EventChannel](https://developer.huawei.com/consumer/en/doc/atomic-references/apis-router#eventchannel). The error information is as follows:

Error message 1: [console]: disposePageLifetime -> trigger page lifetime error, lifetime: onLoad, message: this.eventChannel.on is not a function

Error message 2: [console]: JSVM error stack: TypeError: this.eventChannel.emit is not a function

**Possible causes**

When the [minimum runtime version](https://developer.huawei.com/consumer/en/doc/doccenter-atomic-service/develop-ascf-compatibility) is set to 2.0.0 or later, the **EventChannel** instance of the page to be started has not been initialized in the **onLoad** phase. In this case, if you call methods such as **on** and **emit**, the error message "is not a function" will be displayed.

**Solution**

Move the initialization and use of the **EventChannel** instance from the **onLoad** callback to the **onReady** callback to ensure that the **EventChannel** instance is ready before its methods are called.

**Rectification**

This issue has been resolved in ASCF runtime 2.0.4.
