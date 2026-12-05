---
title: "Agent-powered Reminder (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/agent-powered-reminder
fileName: agent-powered-reminder
lang: en
section: "Guides and API references > Guides > Application Framework > Background Tasks Kit"
updated: "2026-12-02 11:49:45"
---
# Agent-powered Reminder (ArkTS)

#### Introduction

When an application is backgrounded or closed, the system can still send scheduled notifications on behalf of the application. Currently, the following reminder types are supported: timer, calendar, and alarm.To prevent the agent-powered reminder from being abused for advertising and marketing purposes, a control mechanism is added to some devices. As a result, applications cannot directly use this reminder. Please refer to [Control limitations](#constraints) for details.

#### Constraints

- **Devices supported**: The agent-powered reminder applies to mobile phones, tablets, PCs/2-in-1 devices, Vision, and wearables.
- **Control limitations**:

1. Mobile phones, tablets, and PCs/2-in-1 devices are subject to management controls, but Vision and wearables are not.
2. After the control, Calendar Kit can be used to implement the corresponding reminder functionality. For details, see Calendar Kit Development Guide. Alternatively, you can request the agent-powered reminder from Huawei by referring to Requesting the Agent-Powered Reminder. After the request is approved, the corresponding capabilities will be available, and then the corresponding API can be called.

- **Application limitations**:
  The agent-powered reminder is only available to the following types of applications: tools, business, efficiency, financial management, education, life services, travel, healthcare, fitness and health, and games. If your application does not belong to any of the preceding types, you are not eligible to request the reminder. For applications that meet the preceding types, submit the application category screenshot in the attachment during application. To obtain the application category information, sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and choose **Apps and atomic services** > **Release app** > **App information**.
- **Scenario limitations**:
  The agent-powered reminder cannot be requested in marketing scenarios (such as e-commerce, red packet, coupon flash sales, and live streaming reservation). The following are some common scenarios where this permission can be requested:

1. Life reminders (alarms, accounting reminders, time/calendar reminders, expiration reminders, habit check-in, timing reminders, calendar/memorial day reminders, and trip reminders)
2. Fitness and health reminders (workout/training reminders, menstrual cycle reminders, water drinking reminders, dietary logging reminders, blood glucose measurement/medication reminders, sleep reminders, and vaccination/prenatal check-up reminders)
3. Learning reminders (study reminders, course reminders, and vocabulary memorization reminders)
4. Office reminders (shift scheduling and office check-in reminders)
5. Game reminders (reminders for important in-game tasks, including player/asset damage and task completion)

The agent-powered reminder must meet both the application and scenario requirements. A single application may involve multiple scenarios. For example, a game application may involve two scenarios: live streaming reservation and game task completion. Since live streaming reservation is a marketing scenario, the agent-powered reminder cannot be requested.

- Quantity limitations:

1. A maximum of 30 valid or unexpired reminders can be set for a regular application.
2. Since API version 10, the total number of valid and unexpired reminders for all applications cannot exceed 12,000. For API version 9 and earlier versions, the total number of valid and unexpired reminders cannot exceed 2,000.

When the reminder time arrives, the notification center displays the relevant reminder. The reminder remains active and unexpired unless the user touches the CLOSE button, at which point the reminder becomes expired.

For a recurring reminder (for example, a daily reminder), the reminder is always valid regardless of whether the user touches the CLOSE button.

- Redirection limit: The application that is redirected to upon a click on the notification must be the application that requested the agent-powered reminder.

#### Relationship with Other Kits

- When the preset time arrives, notifications created by Notification Kit will be displayed in the notification center. For details about notification styles, see Notification Style.

#### Emulator Support

Starting from API version 20, this capability supports simulator development.

#### Available APIs

The table below uses promise as an example to describe the APIs used for developing agent-powered reminders. For details about more APIs and their usage, see [reminderAgentManager](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-reminderagentmanager).

**Table 1** Main APIs for agent-powered reminders

| API | Description |
| --- | --- |
| publishReminder(reminderReq: ReminderRequest): Promise<number> | Publishes a reminder. |
| cancelReminder(reminderId: number): Promise<void> | Cancels a reminder published. |
| getValidReminders(): Promise<Array<ReminderRequest>> | Obtains all [valid (not yet expired) reminders](#constraints) set by the current application. |
| cancelAllReminders(): Promise<void> | Cancels all reminders set by the current application. |
| addNotificationSlot(slot: NotificationSlot): Promise<void> | Adds a notification slot. |
| removeNotificationSlot(slotType: notification.SlotType): Promise<void> | Removes a notification slot. |

#### How to Develop

#### Requesting the Agent-Powered Reminder

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and click **Development and services**.
2. Find your project and click the application for which you want to request the agent-powered reminder. If there is no corresponding application, [create a HarmonyOS application](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-create-app-0000002247955506).
3. Go to **Project settings** > **Manage open capabilities**, and click **Request** next to **Agent-powered reminder**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/99/v3/xkFgYOXFQM2awf2vy_XCUg/en-us_image_0000002800109654.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=78154C251F43D28724B7A20C01BF4AA9CC861976C6459F54C2960594EC570FA3)
4. On the **New request--Agent-powered reminder** page, enter the reason, upload the screenshots of the agent-powered reminder scenarios and application category, and click **Submit**. To obtain the application category information, sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and choose **Apps and atomic services** > **Release app** > **App information**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/2HO3BGKHS1iKxyzCiHzbzg/en-us_image_0000002828549547.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=62546B0595973EA315760AF7653047C7907B291C4040025327AFDFEF4AF567D5)
5. Return to the **Open capability** page. The original **Request** button changes to **Requesting**. You will receive the request result in eight working days.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/eM_rTggmTZWh-6ad0nTTMw/en-us_image_0000002828669475.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=767328580778B1096BAA05281DFFA07938B921BAE50E444803146C34FCD7629A)
6. After the request is approved, the interaction center will send a notification to you, and **Requesting** will change to a dimmed **Request** button.
7. After the request is approved, select the agent-powered reminder and click **Save** in the upper right corner. Your application has successfully integrated the open capabilities. In this case, you need to generate a new profile file and perform [manual signing](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing) to debug and release your application.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1d/v3/GMjdpUWNTze5orJluYfKzw/en-us_image_0000002800269592.png?HW-CC-KV=V1&HW-CC-Date=20261205T130427Z&HW-CC-Expire=31536000000&HW-CC-Sign=C19B996EC82366320C015144AE0086A56548003A7F268228A8D14665F07B3B8A)

#### Requesting Permissions

Declare the ohos.permission.PUBLISH_AGENT_REMINDER permission. For details, see [Declaring Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions).

#### Requesting Notification Authorization

[Request notification authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/notification-enable). Agent-powered reminders can be used only after being authorized by the user.

#### Developing Functionalities

1. Import the modules.
  ```
  import { notificationManager } from '@kit.NotificationKit';
  import { reminderAgentManager } from '@kit.BackgroundTasksKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Define a reminder. You can define the following types of reminders based on project requirements.
  - Timer
    ```
    let timer: reminderAgentManager.ReminderRequestTimer = {
      reminderType: reminderAgentManager.ReminderType.REMINDER_TYPE_TIMER, // The reminder type is countdown timer.
      ringDuration: Constant.REMINDER_DURATION, // Ringing and vibration duration, in seconds.
      title: context.resourceManager.getStringSync($r('app.string.timer')
        .id), // Reminder title. The value in the "app.string.timer" resource file is "timer".
      content: context.resourceManager.getStringSync($r('app.string.countdown_close')
        .id), // Reminder content. The value in the "app.string.countdown_close" resource file is "timer ended".
      wantAgent: {
        // Information about the target UIAbility that is displayed after the reminder notification is touched.
        pkgName: 'com.example.reminderagentmanager',
        abilityName: 'EntryAbility'
      },
      notificationId: 100, // Notification ID used by the reminder. If there are reminders with the same notification ID, the later one will overwrite the earlier one.
      slotType: notificationManager.SlotType.CONTENT_INFORMATION, // Type of the slot used by the reminder.
      triggerTimeInSeconds: this.countdownTime
    };
    ```
  - Calendar
    ```
    let calendar: reminderAgentManager.ReminderRequestCalendar = {
      reminderType: reminderAgentManager.ReminderType.REMINDER_TYPE_CALENDAR, // The reminder type is calendar event.
      dateTime: {
        // Reminder time.
        year: date.getFullYear(),
        month: date.getMonth() + 1,
        day: date.getDate(),
        hour: date.getHours(),
        minute: date.getMinutes(),
      },
      actionButton: // Set the button type and title displayed for the reminder in the notification panel.
      [{
        title: context.resourceManager.getStringSync($r('app.string.calendar_close')
          .id), // The value in the "app.string.calendar_close" resource file is "disable calendar reminder".
        type: reminderAgentManager.ActionButtonType.ACTION_BUTTON_TYPE_CLOSE
      }],
      // Information about the target UIAbility that is displayed after the reminder notification is touched.
      wantAgent: { pkgName: 'com.example.reminderagentmanager', abilityName: 'EntryAbility' },
      ringDuration: Constant.REMINDER_DURATION, // Ringing and vibration duration, in seconds.
      title: context.resourceManager.getStringSync($r('app.string.calendar')
        .id), // Reminder title. The value in the "app.string.calendar" resource file is "calendar".
      content: context.resourceManager.getStringSync($r('app.string.calendar_reach')
        .id), // Reminder content. The value in the "app.string.calendar_reach" resource file is "calendar reminder time is up".
      slotType: notificationManager.SlotType.CONTENT_INFORMATION  // Type of the slot used by the reminder.
    }
    ```
  - Alarm
    ```
    let alarm: reminderAgentManager.ReminderRequestAlarm = {
      reminderType: reminderAgentManager.ReminderType.REMINDER_TYPE_ALARM, // The reminder type is alarm clock.
      hour: time.hour, // Hour portion of the reminder time.
      minute: time.minute, // Minute portion of the reminder time.
      actionButton: // Set the button type and title displayed for the reminder in the notification panel.
      [
        {
          title: context.resourceManager.getStringSync($r('app.string.alarm_clock_close')
            id), // The value in the "app.string.alarm_clock_close" resource file is "disable alarm".
          type: reminderAgentManager.ActionButtonType.ACTION_BUTTON_TYPE_CLOSE
        },
        {
          title: context.resourceManager.getStringSync($r('app.string.alarm_clock_postpone')
            id), // The value in the "app.string.alarm_clock_postpone" resource file is "snooze alarm".
          type: reminderAgentManager.ActionButtonType.ACTION_BUTTON_TYPE_SNOOZE
        }
      ],
      slotType: notificationManager.SlotType.CONTENT_INFORMATION, // Type of the slot used by the reminder.
      ringDuration: Constant.REMINDER_DURATION, // Ringing and vibration duration, in seconds.
      wantAgent: {
        // Information about the target UIAbility that is displayed after the reminder notification is touched.
        pkgName: 'com.example.reminderagentmanager',
        abilityName: 'EntryAbility'
      },
      title: context.resourceManager.getStringSync($r('app.string.alarm_clock')
        .id), // Reminder title. The value in the "app.string.alarm_clock" resource file is "alarm".
      content: context.resourceManager.getStringSync($r('app.string.alarm_clock_reach')
        .id), // Reminder content. The value in the "app.string.alarm_clock_reach" resource file is "alarm time is up".
      snoozeTimes: 0, // Number of reminder snooze times.
      timeInterval: 0, // Reminder snooze interval, in seconds.
      daysOfWeek: []  // Days of a week when the reminder repeats.
    }
    ```
3. Publish the reminder. After the reminder is published, your application can use the agent-powered reminder feature.
  ```
  let reminderId: number = await reminderAgentManager.publishReminder(
    this.calendarReminders[index].reminderRequestCalendar!);
  Logger.info(TAG, `publish reminder result: id is ${reminderId}`);
  this.calendarReminders[index].reminderId = reminderId;  // Save the ID of the published reminder.
  ```
4. Delete the reminder as required.
  ```
  Logger.info(TAG, `cancel reminder id is ${this.calendarReminders[index].reminderId}`)
  await reminderAgentManager.cancelReminder(this.calendarReminders[index].reminderId);
  ```
