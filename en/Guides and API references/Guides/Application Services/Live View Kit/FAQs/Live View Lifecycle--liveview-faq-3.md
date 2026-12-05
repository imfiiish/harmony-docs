---
title: "Live View Lifecycle"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/liveview-faq-3
fileName: liveview-faq-3
lang: en
section: "Guides and API references > Guides > Application Services > Live View Kit > FAQs"
updated: "2026-12-02 11:48:50"
---
# Live View Lifecycle

#### How to Close a Live View When the App Process Ends

When the app process ends, you can call [liveViewManager.stopLiveView](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/liveview-liveviewmanager#liveviewmanagerstopliveview) in the **onDestroy()** method of the UIAbility lifecycle and set the **keepTime** value of the [PrimaryData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/liveview-liveviewmanager#primarydata) instance to **0** to close the live view immediately.

If the **onDestroy()** method of the app cannot be called due to an abnormal termination of the app process, the live view will not disappear.

Starting from version 26.0.0, live views support automatic closing through a specified lifecycle mode during creation. When calling [liveViewManager.startLiveView](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/liveview-liveviewmanager#liveviewmanagerstartliveview), set the **lifeCycleMode** value of the [LiveView](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/liveview-liveviewmanager#liveview) instance to **AUTO_STOP_WHEN_APP_TERMINATE** to automatically close the live view when the app process ends.

#### How to Automatically Close a Live View by Specifying Its Maximum Lifetime

Starting from version 6.1.1(24), you can control the maximum lifetime of a live view when the app cannot actively stop it. During creation, set the **aliveTime** attribute of the [PrimaryData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/liveview-liveviewmanager#primarydata) instance to enable automatic closing of the live view.

#### Obtaining the Live View Instance for Local Updates and the Restrictions After the Live View Is Cleared

1. When a live view is updated locally, you can call the [liveViewManager.getActiveLiveView](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/liveview-liveviewmanager#liveviewmanagergetactiveliveview) function to obtain the active [LiveView](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/liveview-liveviewmanager#liveview) instance.
2. To end a live view, you are advised to use the [liveViewManager.stopLiveView](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/liveview-liveviewmanager#liveviewmanagerstopliveview) method. If the live view is cleared through **notificationManager.cancel** or **notificationManager.cancelAll**, neither Live View Kit nor Push Kit can update or end the live view again using the same ID.
3. When creating a live view again with the same ID, Live View Kit can create a new live view with that ID, while Push Kit cannot create a live view with that ID again within 12 hours.
