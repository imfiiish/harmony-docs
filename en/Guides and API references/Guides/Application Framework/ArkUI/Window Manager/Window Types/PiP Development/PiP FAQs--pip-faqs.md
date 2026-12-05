---
title: "PiP FAQs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/pip-faqs
fileName: pip-faqs
lang: en
section: "Guides and API references > Guides > Application Framework > ArkUI > Window Manager > Window Types > PiP Development"
updated: "2026-12-02 11:51:57"
---
# PiP FAQs

#### How Can I Play Multiple Video Streams in PiP?

To play multiple video streams in PiP, you can encapsulate each stream into a NodeController through a custom node. Then, when setting up PiP, configure the NodeController as a [customUIController](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-pipwindow#pipconfiguration) to implement playback of multiple video streams.

#### How Do I Switch Nodes in PiP?

You can use the typeNode approach for PiP, which allows you to update the PiP nodes using the [updateContentNode](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-pipwindow#updatecontentnode18) API.

#### What Should I Do When Audio Keeps Playing in the Background After PiP Is Closed?

If the application requests a continuous task, deleting the PiP window by dragging it to the trash bin or tapping the close button will not stop the application process. To handle this, you should listen for the PiP lifecycle and proactively close the task or process upon receiving the STOPPED event.
