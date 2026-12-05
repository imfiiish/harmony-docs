---
title: "FAQs About Using AVCastPickerHelper APIs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/avsession-faq-avcastpickerhelper
fileName: avsession-faq-avcastpickerhelper
lang: en
section: "Guides and API references > Guides > Media > AVSession Kit > AVSession Kit FAQs"
updated: "2026-12-02 11:47:41"
---
# FAQs About Using AVCastPickerHelper APIs

This document describes the typical problems that may occur when audio and video apps use [AVCastPickerHelper](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avcastpickerhelper) APIs, and the methods of locating and solving the problems. You can further locate the faults based on the [media session management error codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-avsession) and HiLog.

#### Why Is the pickerStateChange Listening Callback Repeatedly Triggered?

**Symptom**

[on('pickerStateChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avcastpickerhelper#onpickerstatechange14) is registered for multiple times, and multiple callbacks are received for each status change.

**Possible causes**

If [on('pickerStateChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avcastpickerhelper#onpickerstatechange14) is called repeatedly without unregistering the old listener, both the old and new listeners trigger callback.

**Solution**

If only the latest listener needs to be executed, call [off('pickerStateChange')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-avsession-avcastpickerhelper#offpickerstatechange14) to unregister the existing listener and then register it again.
