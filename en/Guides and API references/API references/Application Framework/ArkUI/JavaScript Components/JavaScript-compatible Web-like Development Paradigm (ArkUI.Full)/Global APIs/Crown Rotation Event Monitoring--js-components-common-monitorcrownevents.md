---
title: "Crown Rotation Event Monitoring"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-components-common-monitorcrownevents
fileName: js-components-common-monitorcrownevents
lang: en
section: "Guides and API references > API references > Application Framework > ArkUI > JavaScript Components > JavaScript-compatible Web-like Development Paradigm (ArkUI.Full) > Global APIs"
updated: "2026-12-02 11:59:20"
---
# Crown Rotation Event Monitoring

This module provides the capability of setting a crown rotation event monitor for the current page. It supports registering a page-level crown rotation event monitor, and is applicable to scenarios where crown rotation operations need to be monitored uniformly at the page level and event distribution needs to be controlled. It is supported only on devices equipped with crown rotation.

The initial APIs of this module are supported since API version 24. Newly added APIs will be marked with a superscript to indicate their earliest API version.

#### setMonitorForCrownEvents

setMonitorForCrownEvents(handler: Function): void

Sets a crown rotation event monitor for the current page. When a crown rotation event is triggered, the monitor triggers a callback.

This monitor is automatically removed when [page routing](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-router) occurs, and can be manually removed using the [clearMonitorForCrownEvents](#clearmonitorforcrownevents) API.

- When page routing occurs, the monitor is automatically removed. Therefore, it is recommended to call this API in the lifecycle callback of onShow on the page.
- Each page supports only one monitor. A newly registered monitor will overwrite the previous one, and the system will use the monitor passed in the last call to this API.
- Do not use this API in app.js, because its behavior is undefined.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Model restriction:** This API can be used only in the FA model.

**Parameters**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| handler | Function | Yes | Callback invoked when the crown rotation event occurs. The callback format is (event)=>{ return false/true; }. When **true** is returned, the crown rotation event is no longer distributed to the component that gains focus. When **false** is returned, the crown rotation event continues to be distributed to the component that gains focus. If the callback returns **undefined** or no value, the default value is **false**. The crown rotation event information can be obtained through the input parameter. For details about the event information, see **Table 1 CrownEvent object attributes**. |

**Table 1** CrownEvent

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| timestamp | number | No | No | Timestamp, indicating the time elapsed since system startup when the event occurs. Unit: ms. |
| angularVelocity | number | No | No | Rotation angular velocity, indicating the angle rotated per second. The rotation angular velocity is a positive number when the crown is rotated counterclockwise, and a negative number when rotated clockwise. Unit: °/s |
| degree | number | No | No | Relative rotation angle. The relative rotation angle is a positive number when the crown is rotated counterclockwise, and a negative number when rotated clockwise. Unit: degree. Value range: [-360, 360] |

#### clearMonitorForCrownEvents

clearMonitorForCrownEvents(): void

Clears the crown rotation event monitor for the current page. This API applies to scenarios where the page no longer needs to monitor crown rotation events, or where the default response of the focused component to crown rotation events needs to be restored.

**System capability:** SystemCapability.ArkUI.ArkUI.Full

**Model restriction:** This API can be used only in the FA model.

#### Example

#### Example 1: Setting a Crown Rotation Event Monitor

This example describes how to set a crown rotation event monitor for a page through [setMonitorForCrownEvents](#setmonitorforcrownevents), and control whether the **List** component responds to the crown rotation event through the callback's return value of the monitor.

Since API version 24, the [setMonitorForCrownEvents](#setmonitorforcrownevents) and [clearMonitorForCrownEvents](#clearmonitorforcrownevents) APIs are added.

```
/* xxx.css */
.container {
    flex-direction: column;
    width: 100%;
    margin-top: 10px;
    align-items: center;
}
.title {
    text-align: center;
    font-size: 50px;
    font-weight: 500;
    margin-left: 12px;
}

.text {
    font-size: 50px;
    font-weight: 500;
    margin-left: 200px;
}
.listItem {
    width: 100%;
    height: 100px;
    line-height: 60px;
    border-bottom: 1px solid #DEDEDE;
    font-size: 20px;
}
.btn{
    width: 380px;
    height: 100px;
    font-size: 36px;
    margin: 10px;
}
```

```
<!-- xxx.hml -->
<div class="container">
    <text class="title">
        {{ title }}
    </text>
    <button class="btn" type="capsule" value="clearMonitor" onclick="clearMonitor"></button>
    <button class="btn" type="capsule" value="flagChange" onclick="flagChange"></button>
    <list class="list" focusable="true" scrollpage="true">
        <list-item for="{{ array }}" class="listItem">
            <text class="text" onclick="toggleShow" show="{{ visible }}">{{ $item.value }}</text>
        </list-item>
    </list>
</div>
```

```
// xxx.js
export default {
    data: {
        title: 'TestPage',
        count: 0,
        display: true,
        array: [
            { 'value': 'TestListItem0' },
            { 'value': 'TestListItem1' },
            { 'value': 'TestListItem2' },
            { 'value': 'TestListItem3' },
            { 'value': 'TestListItem4' },
            { 'value': 'TestListItem5' },
            { 'value': 'TestListItem6' },
            { 'value': 'TestListItem7' },
            { 'value': 'TestListItem8' },
            { 'value': 'TestListItem9' },
        ],
        flag: false
    },
    onShow() {
        setMonitorForCrownEvents((event) => {
            console.info('event timestamp is: ', event.timeStamp, ', angularVelocity is: ',
                event.angularVelocity);
            console.info('rotate is: ', event.rotate);
            return this.flag;
        });
    },
    flagChange() {
        this.flag = !this.flag;
    },
    clearMonitor() {
        clearMonitorForCrownEvents();
    }
}
```
