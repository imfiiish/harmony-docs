---
title: "What is the mechanism of applying for the notification permission with the requestEnableNotification API?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-notification-kit-6
fileName: faqs-notification-kit-6
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Service Development > Notification Kit"
updated: "2026-05-15 01:46:20"
---
# What is the mechanism of applying for the notification permission with the requestEnableNotification API?

- If requestEnableNotification is executed for the first time, a dialog box for applying for the notification permission is displayed. The callback function of this API is irrelevant to whether the user is authorized.
- If requestEnableNotification is not executed for the first time, the dialog box for applying for the notification permission is not displayed. In addition, a success message is returned regardless of whether the user grants the notification permission.
