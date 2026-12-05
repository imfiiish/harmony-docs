---
title: "How do I implement the automatic pause feature on an application based on the audio output device change information?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-audio-17
fileName: faqs-audio-17
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Media Development > Audio and Video > Audio"
updated: "2026-05-15 01:46:53"
---
# How do I implement the automatic pause feature on an application based on the audio output device change information?

**Symptom**

When **audioRoutingManager.on('deviceChange')** is used to listen for the device change information, the application automatically pauses during normal playback.

**Possible Causes**

**audioRoutingManager.on('deviceChange')** is used to listen for the connection status changes of global input and output devices, not bound to audio streams. Therefore, you are not advised to implement the automatic pause feature based on this API.

**Solution**

You can use [audioRenderer.on('outputDeviceChangeWithInfo')](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-audio-audiorenderer#onoutputdevicechangewithinfo11) to listen for the audio output device changes and the causes. When the audio output device is changed due to the online/offline status change, forcible user selection, device preemption, or device selection policy change, the system uses this API to notify the application of the change, including the audio output device information and change reason. The application can process services based on the change reason. For details, see [Device Change Reason](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/audio-output-device-change#device-change-reason).
