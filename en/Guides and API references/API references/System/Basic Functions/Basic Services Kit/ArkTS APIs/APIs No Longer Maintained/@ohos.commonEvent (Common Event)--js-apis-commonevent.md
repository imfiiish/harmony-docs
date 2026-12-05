---
title: "@ohos.commonEvent (Common Event)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-commonevent
fileName: js-apis-commonevent
lang: en
section: "Guides and API references > API references > System > Basic Functions > Basic Services Kit > ArkTS APIs > APIs No Longer Maintained"
updated: "2026-12-02 12:02:20"
---
# @ohos.commonEvent (Common Event)

The **CommonEvent** module provides capabilities to publish, subscribe to, and unsubscribe from common events, as well as obtain and modify the common event result code and result data.

This API has been supported since API version 7 and deprecated since API version 9. You are advised to use [@ohos.commonEventManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-commoneventmanager) instead.

#### Modules to Import

```
import commonEvent from '@ohos.commonEvent';
```

#### Support

[System common events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/common-event-glossary#system-common-event) refer to events released by system services or system apps. Subscribing to these events requires specific permissions. To publish or subscribe to this type of event, you must follow the event-specific definitions.

For details about the definitions of all system common events, see [System Common Events](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/commonevent-definitions).

#### commonEvent.publish(deprecated)

publish(event: string, callback: AsyncCallback<void>): void

Publishes a common event with given properties. This API uses an asynchronous callback to return the result.

This API has been supported since API version 7 and deprecated since API version 9. You are advised to use [commonEventManager.publish](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-commoneventmanager#commoneventmanagerpublish) instead.

**System capability**: SystemCapability.Notification.CommonEvent

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | string | Yes | Common event to publish. The value can contain a maximum of 254 bytes. Excess content will be truncated. |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. If the operation is successful, **err** is **undefined**; otherwise, **err** is an error object. |

**Example**

```
import Base from '@ohos.base';

// Callback for common event publication.
let publishCallBack = (err: Base.BusinessError) => {
    if (err.code) {
        console.error(`publish failed, code is ${err.code}, message is ${err.message}`);
    } else {
        console.info('publish');
    }
}

// Publish a common event.
commonEvent.publish("event", publishCallBack);
```

#### commonEvent.publish(deprecated)

publish(event: string, options: CommonEventPublishData, callback: AsyncCallback<void>): void

Publishes a common event with given properties. This API uses an asynchronous callback to return the result.

This API has been supported since API version 7 and deprecated since API version 9. You are advised to use [commonEventManager.publish](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-commoneventmanager#commoneventmanagerpublish-1) instead.

**System capability**: SystemCapability.Notification.CommonEvent

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| event | string | Yes | Common event to publish. The value can contain a maximum of 254 bytes. Excess content will be truncated. |
| options | [CommonEventPublishData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-commonevent-commoneventpublishdata) | Yes | Properties of the common event to publish. |
| callback | AsyncCallback<void> | Yes | Callback used to return the result. If the operation is successful, **err** is **undefined**; otherwise, **err** is an error object. |

**Example**

```
import Base from '@ohos.base';
import CommonEventManager from '@ohos.commonEventManager';

// Information of a common event.
let options:CommonEventManager.CommonEventPublishData = {
    code: 0,             // Initial code of the common event.
    data: "initial data", // Initial data of the common event.
    isOrdered: true  // The common event is an ordered one.
};

// Callback for common event publication.
let publishCallBack = (err: Base.BusinessError) => {
    if (err.code) {
        console.error(`publish failed, code is ${err.code}, message is ${err.message}`);
    } else {
        console.info("publish");
    }
}

// Publish a common event.
commonEvent.publish("event", options, publishCallBack);
```

#### commonEvent.createSubscriber(deprecated)

createSubscriber(subscribeInfo: CommonEventSubscribeInfo, callback: AsyncCallback<CommonEventSubscriber>): void

Creates a subscriber. This API uses an asynchronous callback to return the result.

This API has been supported since API version 7 and deprecated since API version 9. You are advised to use [commonEventManager.createSubscriber](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-commoneventmanager#commoneventmanagercreatesubscriber) instead.

**System capability**: SystemCapability.Notification.CommonEvent

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| subscribeInfo | [CommonEventSubscribeInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-commonevent-commoneventsubscribeinfo) | Yes | Subscriber information. |
| callback | AsyncCallback<[CommonEventSubscriber](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-commonevent-commoneventsubscriber)> | Yes | Callback used to return the result. If the public event subscriber is created successfully, **err** is **undefined** and **data** is the public event subscriber obtained. Otherwise, **err** is an error object. |

**Example**

```
import Base from '@ohos.base';
import CommonEventManager from '@ohos.commonEventManager';

let subscriber:CommonEventManager.CommonEventSubscriber; // Save the successfully created subscriber object, which is used later to subscribe and unsubscribe.

// Subscriber information.
let subscribeInfo:CommonEventManager.CommonEventSubscribeInfo = {
    events: ["event"]
};

// Callback for subscriber creation.
let createCallBack = (err:Base.BusinessError, commonEventSubscriber:CommonEventManager.CommonEventSubscriber) => {
    if (err.code) {
        console.error(`createSubscriber failed, code is ${err.code}, message is ${err.message}`);
    } else {
        console.info("createSubscriber");
        subscriber = commonEventSubscriber;
    }
}

// Create a subscriber.
commonEvent.createSubscriber(subscribeInfo, createCallBack);
```

#### commonEvent.createSubscriber(deprecated)

createSubscriber(subscribeInfo: CommonEventSubscribeInfo): Promise<CommonEventSubscriber>

Creates a subscriber. This API uses a promise to return the result.

This API has been supported since API version 7 and deprecated since API version 9. You are advised to use [commonEventManager.createSubscriber](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-commoneventmanager#commoneventmanagercreatesubscriber-1) instead.

**System capability**: SystemCapability.Notification.CommonEvent

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| subscribeInfo | [CommonEventSubscribeInfo](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-commonevent-commoneventsubscribeinfo) | Yes | Subscriber information. |

**Return value**

| Type | Description |
| --- | --- |
| Promise<[CommonEventSubscriber](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-commonevent-commoneventsubscriber)> | Promise used to return the subscriber object. |

**Example**

```
import Base from '@ohos.base';
import CommonEventManager from '@ohos.commonEventManager';

let subscriber:CommonEventManager.CommonEventSubscriber; // Used to save the successfully created subscriber object, which is subsequently used to complete subscription and unsubscription.

// Subscriber information.
let subscribeInfo:CommonEventManager.CommonEventSubscribeInfo = {
    events: ["event"]
};

// Create a subscriber.
commonEvent.createSubscriber(subscribeInfo).then((commonEventSubscriber:CommonEventManager.CommonEventSubscriber) => {
    console.info("createSubscriber");
    subscriber = commonEventSubscriber;
}).catch((err:Base.BusinessError) => {
    console.error(`createSubscriber failed, code is ${err.code}, message is ${err.message}`);
});
```

#### commonEvent.subscribe(deprecated)

subscribe(subscriber: CommonEventSubscriber, callback: AsyncCallback<CommonEventData>): void

Subscribes to common events. This API uses an asynchronous callback to return the result.

This API has been supported since API version 7 and deprecated since API version 9. You are advised to use [commonEventManager.subscribe](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-commoneventmanager#commoneventmanagersubscribe) instead.

**System capability**: SystemCapability.Notification.CommonEvent

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| subscriber | [CommonEventSubscriber](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-commonevent-commoneventsubscriber) | Yes | Subscriber object. |
| callback | AsyncCallback<[CommonEventData](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-commonevent-commoneventdata)> | Yes | Callback used to return the result. If the public event is subscribed to successfully, **err** is **undefined** and **data** is the public event data obtained. Otherwise, **err** is an error object. |

**Example**

```
import Base from '@ohos.base';
import CommonEventManager from '@ohos.commonEventManager';

let subscriber:CommonEventManager.CommonEventSubscriber; // Used to save the successfully created subscriber object, which is subsequently used to subscribe to and unsubscribe from events.

// Subscriber information.
let subscribeInfo:CommonEventManager.CommonEventSubscribeInfo = {
    events: ["event"]
};

// Callback for common event subscription.
let subscribeCallBack = (err:Base.BusinessError, data:CommonEventManager.CommonEventData) => {
    if (err.code) {
        console.error(`subscribe failed, code is ${err.code}, message is ${err.message}`);
    } else {
        console.info("subscribe " + JSON.stringify(data));
    }
}

// Callback for subscriber creation.
let createCallBack = (err:Base.BusinessError, commonEventSubscriber:CommonEventManager.CommonEventSubscriber) => {
    if (err.code) {
        console.error(`createSubscriber failed, code is ${err.code}, message is ${err.message}`);
    } else {
        console.info("createSubscriber");
        subscriber = commonEventSubscriber;
         // Subscribe to the common event.
        commonEvent.subscribe(subscriber, subscribeCallBack);
    }
}

// Create a subscriber.
commonEvent.createSubscriber(subscribeInfo, createCallBack);
```

#### commonEvent.unsubscribe(deprecated)

unsubscribe(subscriber: CommonEventSubscriber, callback?: AsyncCallback<void>): void

Unsubscribes from common events. This API uses an asynchronous callback to return the result.

This API has been supported since API version 7 and deprecated since API version 9. You are advised to use [commonEventManager.unsubscribe](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-commoneventmanager#commoneventmanagerunsubscribe) instead.

**System capability**: SystemCapability.Notification.CommonEvent

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| subscriber | [CommonEventSubscriber](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-commonevent-commoneventsubscriber) | Yes | Subscriber object. |
| callback | AsyncCallback<void> | No | Callback used to return the result. If the public event is unsubscribed from successfully, **err** is **undefined**; otherwise, **err** is an error object. |

**Example**

```
import Base from '@ohos.base';
import CommonEventManager from '@ohos.commonEventManager';

let subscriber:CommonEventManager.CommonEventSubscriber;    // Used to save the successfully created subscriber object, which is subsequently used to complete subscription and unsubscription.

// Subscriber information.
let subscribeInfo:CommonEventManager.CommonEventSubscribeInfo = {
    events: ["event"]
};

// Callback for common event subscription.
let subscribeCallBack = (err:Base.BusinessError, data:CommonEventManager.CommonEventData) => {
    if (err.code) {
        console.error(`subscribe failed, code is ${err.code}, message is ${err.message}`);
    } else {
        console.info("subscribe " + JSON.stringify(data));
    }
}

// Callback for subscriber creation.
let createCallBack = (err:Base.BusinessError, commonEventSubscriber:CommonEventManager.CommonEventSubscriber) => {
    if (err.code) {
        console.error(`createSubscriber failed, code is ${err.code}, message is ${err.message}`);
    } else {
        console.info("createSubscriber");
        subscriber = commonEventSubscriber;
         // Subscribe to the common event.
        commonEvent.subscribe(subscriber, subscribeCallBack);
    }
}

// Callback for common event unsubscription.
let unsubscribeCallback = (err: Base.BusinessError) => {
    if (err.code) {
        console.error(`unsubscribe failed, code is ${err.code}, message is ${err.message}`);
    } else {
        console.info("unsubscribe");
    }
}

// Create a subscriber.
commonEvent.createSubscriber(subscribeInfo, createCallBack);

// Unsubscribe from the common event.
// Note: This API must be called after the subscriber is created successfully (that is, after the createCallBack callback is executed). This example only shows the API usage.
commonEvent.unsubscribe(subscriber, unsubscribeCallback);
```
