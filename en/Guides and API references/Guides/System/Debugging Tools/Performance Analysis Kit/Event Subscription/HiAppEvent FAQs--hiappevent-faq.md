---
title: "HiAppEvent FAQs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hiappevent-faq
fileName: hiappevent-faq
lang: en
section: "Guides and API references > Guides > System > Debugging Tools > Performance Analysis Kit > Event Subscription"
updated: "2026-12-02 11:53:14"
---
# HiAppEvent FAQs

#### What should I do if the subscribed events cannot be found?

**Symptom**

In the development and debugging phase, when a fault such as crash or freeze occurs, the events subscribed through HiAppEvent cannot be obtained in the **HiLog** window of DevEco Studio.

**Possible Causes and Solutions**

The application exits after the crash or freeze event occurs.

You can restart the application and view the event content.

#### What should I do if the external_log file cannot be obtained?

**Symptom**

The following log appears in HiLog:

- eventInfo.params.external_log=[]
- HiAppEvent file does not exist

**Possible Causes and Solutions**

**Scenario 1**

The directory containing the **external_log** file reaches its space limit.

The **external_log** file is stored in the [application sandbox](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-sandbox-directory), and the directory space is limited. You can use the **log_over_limit** field to determine whether the directory containing the external_log file reaches its space limit. If the value of **log_over_limit** is **true**, the directory reaches its space limit and the log file cannot be written.

**external_log** is a string array. For example:

**external_log=["/data/storage/el2/log/hiappevent/APP_CRASH_timestamp_xxxx.log"]**.

**Solutions**

Clear historical log files by referring to the solution in [What should I do if the external_log file cannot be deleted](#what-should-i-do-if-the-external_log-file-cannot-be-deleted).

**Scenario 2**

Some system events (such as time-consuming launch events) do not have **external_log** files.

**Solutions**

Check whether the event contains **external_log** by referring to [System Events](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/event-subscription-overview#system-events).

**Scenario 3**

The fault event occurs before the event subscription.

System events are not subscribed to before the **addWatcher()** API is called. Therefore, the events before event subscription do not have the **external_log** file.

**Solutions**

Check whether the event occurs before the event subscription. The **external_log** file of an event can be obtained only when the event occurs after event subscription.

**Scenario 4**

The system event fails to be triggered.

If no system event occurs, no **external_log** file is generated.

**Solutions**

Obtain other logs of the system event to check whether the system event is triggered successfully.

**Scenario 5**

The **external_log** file is deleted after being generated.

For example, the system event C is subscribed to by modules A and B in an application. After processing the callback of system event C, module A deletes the **external_log** file. When module B accesses the **external_log** file in the callback of system event C, a message is displayed, indicating that the log file does not exist.

**Solutions**

Check whether the **external_log** file is deleted by other modules.

#### What should I do if the external_log file cannot be deleted

**Symptom**

The directory containing the **external_log** files reaches its space limit, but the **external_log** files cannot be deleted.

**Solution**

- If you have the permission to access the /data/app/el2/100/log/application bundle name directory on the device, you can manually delete the external_log files. The file directory is /data/app/el2/100/log/application bundle name/hiappevent (or resourcelimit, or watchdog).

If you do not have permission to access the **/data/app/el2/100/log/application package name** directory on the device, you can delete the **external_log** log files in the app code. A code example is provided below. For the file deletion API, see [fileIo.unlink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-file-fs#fileiounlink).

**Code Example**

```
import { fileIo } from '@kit.CoreFileKit';
import { BusinessError } from '@kit.BasicServicesKit';
import { hiAppEvent, hilog } from '@kit.PerformanceAnalysisKit';

  hiAppEvent.addWatcher({
    // Set the watcher name. The system identifies different watchers based on their names.
    name: "AppCrashWatcher",
    // Set the subscription filters. For example, subscribe to the crash event of the system event.
    appEventFilters: [
      {
        domain: hiAppEvent.domain.OS,
        names: [hiAppEvent.event.APP_CRASH]
      }
    ],
    // Implement the onReceive callback, which is called in real time after an event is detected.
    onReceive: (domain: string, appEventGroups: Array<hiAppEvent.AppEventGroup>) => {
      hilog.info(0x0000, 'testTag', `domain=${domain}`);
      for (const eventGroup of appEventGroups) {
        hilog.info(0x0000, 'testTag', `HiAppEvent eventName=${eventGroup.name}`);
        for (const eventInfo of eventGroup.appEventInfos) {
          // Obtain the timestamp of the crash event.
          hilog.info(0x0000, 'testTag', `HiAppEvent eventInfo.params.time=${JSON.stringify(eventInfo.params['time'])}`);
          // Obtain the bundle name of the crashed application.
          hilog.info(0x0000, 'testTag', `HiAppEvent eventInfo.params.bundle_name=${JSON.stringify(eventInfo.params['bundle_name'])}`);
          // Obtain the error log file about the crash event.
          hilog.info(0x0000, 'testTag', `HiAppEvent eventInfo.params.external_log=${JSON.stringify(eventInfo.params['external_log'])}`);

          if (eventInfo.params['external_log'] != undefined) {
            for (let index = 0; index < eventInfo.params['external_log'].length; ++index) {
              let externalLog: string = eventInfo.params['external_log'][index];
              hilog.info(0x0000, 'testTag', `externalLog=${externalLog}`);
              // Verify the access permission.
              let res = fileIo.accessSync(externalLog);
              if (res) {
                hilog.info(0x0000, 'testTag', `HiAppEvent file exists`);
              } else {
                hilog.error(0x0000, 'testTag', `HiAppEvent file does not exist`);
              }
              // Verify the read and write permissions.
              fileIo.open(externalLog, fileIo.OpenMode.READ_WRITE).then((file: fileIo.File) => {
              hilog.info(0x0000, 'testTag', `HiAppEvent file=${externalLog} fd=${file.fd}`);
              fileIo.closeSync(file);
              }).catch((err: BusinessError) => {
                hilog.error(0x0000, 'testTag',
                `HiAppEvent open file=${externalLog} failed with error message=${err.message}, error code=${err.code}`);
              });
              // Delete the external_log file.
              fileIo.unlink(externalLog).then(() => {
                hilog.info(0x0000, 'testTag', "HiAppEvent remove file:" + externalLog + " succeed");
              }).catch((err: BusinessError) => {
                hilog.error(0x0000, 'testTag', "HiAppEvent remove file:" + externalLog + " failed with error message: " + err.message +
                ", error code: " + err.code);
              });
            }
          }
        }
      }
    }
  });
```

Log about accessing and deleting the **external_log** file:

```
externalLog=/data/storage/el2/log/hiappevent/APP_CRASH_1751081104816_35595.log
HiAppEvent file exists
HiAppEvent file=/data/storage/el2/log/hiappevent/APP_CRASH_1751081104816_35595.log fd=61
HiAppEvent remove file:/data/storage/el2/log/hiappevent/APP_CRASH_1751081104816_35595.log succeed
```

The path of **external_log** is the application sandbox directory, not the actual physical path. The application has the permission to access its own sandbox directory. The **external_log** space is limited. After processing log files, delete them in a timely manner.

#### Does a thread or process receive only its own event callbacks within the same application?

No, the thread or process also receives event callbacks from other threads or processes within the same application. For example, if an application has two processes (process A and process B) and process A has called **addWatcher()** to subscribe to crash events, process A can receive the crash callback when process B crashes. As long as the application names of processes A and B are the same, the callback can be received.

**API Reference**

[hiAppEvent.addWatcher](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-hiviewdfx-hiappevent#hiappeventaddwatcher)
