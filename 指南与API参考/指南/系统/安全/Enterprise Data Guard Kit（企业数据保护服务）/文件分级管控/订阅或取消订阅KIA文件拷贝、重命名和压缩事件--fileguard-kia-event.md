---
title: "订阅或取消订阅KIA文件拷贝、重命名和压缩事件"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/fileguard-kia-event
fileName: fileguard-kia-event
lang: cn
section: "指南与API参考 > 指南 > 系统 > 安全 > Enterprise Data Guard Kit（企业数据保护服务） > 文件分级管控"
updated: "2026-11-30 07:14:54"
---
# 订阅或取消订阅KIA文件拷贝、重命名和压缩事件

#### 场景介绍

为应用提供监听或取消监听KIA文件拷贝、重命名和压缩事件的能力，当KIA文件发生拷贝、重命名或压缩时，通过回调函数，返回KIA事件信息。

#### 接口说明

详细接口说明可参考[接口文档](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataguard-fileguard)。

| 接口名 | 描述 |
| --- | --- |
| [on](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataguard-fileguard#onkiacopy)(type: 'kiaCopy', callback: Callback<string>): void | 订阅KIA文件拷贝事件，需在业务初始化时注册。当用户拷贝KIA文件时会触发回调。 |
| [off](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataguard-fileguard#offkiacopy)(type: 'kiaCopy', callback?: Callback<string>): void | 取消订阅KIA文件拷贝事件。 |
| [on](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataguard-fileguard#onkiarename)(type: 'kiaRename', callback: Callback<string>): void | 订阅KIA文件重命名事件，需在业务初始化时注册。当用户重命名KIA文件时会触发回调。 |
| [off](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataguard-fileguard#offkiarename)(type: 'kiaRename', callback?: Callback<string>): void | 取消订阅KIA文件重命名事件。 |
| [on](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataguard-fileguard#onkiacompress)(type: 'kiaCompress', callback: Callback<string>): void | 订阅KIA文件压缩事件，需在业务初始化时注册。当用户压缩KIA文件时会触发回调。 |
| [off](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataguard-fileguard#offkiacompress)(type: 'kiaCompress', callback?: Callback<string>): void | 取消订阅KIA文件压缩事件。 |

#### 开发步骤

1. 导入模块。
  ```
  import { fileGuard } from '@kit.EnterpriseDataGuardKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  ```
2. 初始化[FileGuard](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataguard-fileguard#fileguard)对象guard，调用接口on，订阅KIA文件拷贝、重命名和压缩事件。
  ```
  const TAG: string = 'FileGuard_KIAVariantEvent';
  const DOMAIN: number = 0x0000;
  
  /**
   * KIA文件拷贝回调事件
   */
  function onKiaCopyCallback(eventData: string) {
    hilog.info(DOMAIN, TAG, `Succeeded in receiving kia copy eventData: ${eventData}.`);
  }
  
  /**
   * KIA文件重命名回调事件
   */
  function onKiaRenameCallback(eventData: string) {
    hilog.info(DOMAIN, TAG, `Succeeded in receiving kia rename eventData: ${eventData}.`);
  }
  
  /**
   * KIA文件压缩回调事件
   */
  function onKiaCompressCallback(eventData: string) {
    hilog.info(DOMAIN, TAG, `Succeeded in receiving kia compress eventData: ${eventData}.`);
  }
  
  /**
   * 订阅KIA文件拷贝、重命名和压缩事件
   */
  function listenKIAEvent() {
    let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
    try {
      guard.on('kiaCopy', onKiaCopyCallback);
      guard.on('kiaRename', onKiaRenameCallback);
      guard.on('kiaCompress', onKiaCompressCallback);
      hilog.info(DOMAIN, TAG, `Succeeded in monitoring the KIA event.`);
    } catch (e) {
      hilog.error(DOMAIN, TAG, `Failed to monitor the KIA event. Code: ${e.code}, message: ${e.message}.`);
    }
  }
  ```
3. 初始化[FileGuard](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/dataguard-fileguard#fileguard)对象guard，调用接口off，取消订阅KIA文件拷贝、重命名和压缩事件。
  ```
  const TAG: string = 'FileGuard_KIAVariantEvent';
  const DOMAIN: number = 0x0000;
  
  // ...
  /**
   * 取消订阅KIA文件拷贝、重命名和压缩事件
   */
  function unListenKIAEvent() {
    let guard: fileGuard.FileGuard = new fileGuard.FileGuard();
    try {
      guard.off('kiaCopy');
      guard.off('kiaRename');
      guard.off('kiaCompress');
      hilog.info(DOMAIN, TAG, `Succeeded in cancelling monitoring the KIA event.`);
    } catch (e) {
      hilog.error(DOMAIN, TAG, `Failed to cancel monitoring the KIA event. Code: ${e.code}, message: ${e.message}.`);
    }
  }
  ```
