---
title: "Service Quota"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/devicesecurity-quota
fileName: devicesecurity-quota
lang: en
section: "Guides and API references > Guides > System > Security > Device Security Kit"
updated: "2026-12-02 11:52:41"
---
# Service Quota

| Function | Description |
| --- | --- |
| DeviceVerify | API quota: By default, each app can call the DeviceVerify REST APIs for up to 100,000 times every day. If you need to change the service quota for an application, [submit a ticket online](https://developer.huawei.com/consumer/en/support/feedback/#/). - Issue category: Select **HarmonyOS NEXT > System > Device Security Kit**. - Problem description: Enter the application reason, application name, quota size, and application scenario. We will send you the application result within five working days. Please check your phone and email for updates. |
| SafetyDetect | - System integrity check API: Each app can call this API for up to 10,000 times per day and 5 times per minute on each device. - URL check API: Each app can call this API for up to 10,000 times per day on each device. - Enhanced system integrity check API: Each app can call this API for up to 10,000 times per day and 5 times per minute on each device. - Unified risk control credential query API: Each app can call this API for up to 5 times per minute and 20 times per day on each device. A maximum of 10 concurrent calls are supported on each device. |
| BusinessRiskIntelligentDetection | - Fraud detection API: Each app can call this API for up to 10 times per day on each device. - Simulated click detection API: Each app can call this API for up to 10 times every 30 seconds and up to 20 times per day on each device. - Enhanced simulated click detection API: Each app can call this API for up to 10 times every 30 seconds and up to 20 times per day on each device. |
| RiskControlEngine | Each app can call the API for up to 10 times per day on each device. |
| SecurityAudit | - Notification event subscription: Each app can create up to two clients for notification event management on each device. A single device can have up to 16 clients for notification event management. - Authentication event subscription: Each app can create up to two clients for authentication event management on each device. A single device can have up to 16 clients for authentication event management. |
