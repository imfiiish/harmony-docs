---
title: "Emitter与EventHub事件通信机制常见问题"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-dev-faq/ability-kit-faq-0005
fileName: ability-kit-faq-0005
lang: cn
section: "问题处理与运维 > 开发与测试问题 > 应用框架开发 > 程序框架 > 程序框架（Ability） > 常见问题"
updated: "2026-10-27 03:21:52"
---
# Emitter与EventHub事件通信机制常见问题

**Q：emitter和eventHub有哪些使用场景？**

A

：Emitter提供跨线程事件的发送和处理功能，包括事件的持续订阅、单次订阅、取消订阅及事件队列的发送。

1. 订阅事件：
  ```
  import { emitter } from '@kit.BasicServicesKit'; 
  
  const TAG: string = 'ThreadModel';
  ```
  ```
  // Define an event with an eventId of 1
  let event: emitter.InnerEvent = {
    eventId: 1
  };
  
  // Execute the callback after receiving an event with eventId 1
  let callback = (eventData: emitter.EventData): void => {
    this.getUIContext().getPromptAction().showToast({
      message: JSON.stringify(eventData)
    });
  };
  
  // Subscribe to events with eventId 1
  emitter.on(event,callback);
  this.getUIContext().getPromptAction().showToast({
    message: 'subscribe_success'
  });
  ```
2. 发送事件：
  ```
  import { emitter } from '@kit.BasicServicesKit';
  ```
  ```
  // Define an event with an eventId of 1 and a priority of Low 
  let event: emitter.InnerEvent = {
    eventId: 1,
    priority: emitter.EventPriority.LOW
  };
  
  let eventData: emitter.EventData = {
    data: {
      content: 'c',
      id: 1,
      isEmpty: false
    }
  };
  
  // Send an event with eventId 1 and the event content is eventData
  emitter.emit(event,eventData);
  ```
  EventHub提供同线程内事件的发送与处理功能，包括事件订阅、取消订阅及触发。以UIAbility组件与UI的数据同步为例，具体使用方法请参考相关文档。
  参考链接：[UIAbility组件与UI的数据同步](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/uiability-data-sync-with-ui)。
