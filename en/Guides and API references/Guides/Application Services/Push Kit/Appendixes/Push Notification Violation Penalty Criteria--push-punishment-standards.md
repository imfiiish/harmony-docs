---
title: "Push Notification Violation Penalty Criteria"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-punishment-standards
fileName: push-punishment-standards
lang: en
section: "Guides and API references > Guides > Application Services > Push Kit > Appendixes"
updated: "2026-12-02 11:48:47"
---
# Push Notification Violation Penalty Criteria

#### Violation Types, Violation Actions, and Penalty Criteria

If your app is found to be in violation of our policies, your developer account will receive a notification email or SMS message from Push Kit. Please follow the instructions provided in the notification to check the specific violations and corresponding penalties.

| **Violation Type and Action** | **Penalty Criterion** |
| --- | --- |
| **Type 1: poor user experience caused by violations of rules governing notification layout, redirection action, notification content, notification classification, and notification switch authorization** **[Notification layout](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-specification#notification-layout) violation** · Forging push messages of other apps, including forging app names, app icons, and message content. · Hiding your app name or icon in a notification. · Sending notifications that violate layout design guidelines. · Misusing notification layouts, such as setting notification background images or changing the font color of notification text. · Modifying the one-tap deletion button. · Sending a same notification repeatedly to disturb users. · Using a notification title the same as the notification body. · Forcibly pinning a specific notification to the top by re-using an existing ongoing notification. · Forcibly pinning a notification to the top without authorization. · Pushing a notification that cannot be directly deleted. · Forging banner notifications or lock screen notifications. **[Notification redirection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-specification#notification-redirection) violation** · Launching an app process in the background via push messages. · Waking up another app via push messages. · Inducing users to download a third-party app via push messages. · Linking to an illegal website when a user taps the notification. **[Notification content principle](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-detail-rules#notification-content-principles) violation** · Pushing a notification that violates the consistency, accuracy, readability, or compliance principle. **Notification classification violation** · Incorrect notification classification, violating the rules specified in [Message Classification Standards and Notification Modes](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-apply-right#message-classification-standards-and-notification-modes). **[Notification switch authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-specification#notification-switch-authorization) violation** · Not asking a user whether to allow notifications in a pop-up when your app is launched for the first time. · Enabling notifications without user consent. · Combining multiple event notification permissions into a single authorization prompt, misleading users into enabling all notifications with a single tap. **[Notification frequency](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-apply-right#notification-message-frequency-control-rules) violation** · Pushing news and marketing messages in violation of the notification message [frequency control rules](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-apply-right#notification-message-frequency-control-rules). **Other** · Malicious mutual keeping alive among apps. · Other actions that affect the experience of Huawei device users. **NOTE** Maliciously keeping an app alive refers to the act of bringing an app's process back to life without a user's consent and beyond what is necessary for normal app functionality. | Penalties for violations within the last 12 months: · **Penalty for the first-time violation**: You will receive a warning email. Failure to complete rectification within 7 calendar days will constitute a second-time violation and incur corresponding penalties. · **Penalty for the second-time violation**: Your app will be suspended from sending news and marketing messages for 7 calendar days. Failure to complete rectification within 7 calendar days will constitute a third-time violation and incur corresponding penalties. · **Penalty for the third-time violation**: All messages will be silenced within 30 calendar days. Failure to complete rectification within 7 calendar days will constitute a fourth-time violation and incur corresponding penalties. · **Penalty for the fourth-time and more violations**: All messages will be silenced within 90 calendar days, and your app can send up to two messages each day to a device. **NOTE** · Non-compliant apps must complete rectification within 7 calendar days upon warning issuance, and the rectification results must be reported. Otherwise, stricter penalties will be imposed. · When submitting the rectification feedback, please refer to the [Rectification Commitment Letter](#rectification-commitment-letter). · If an app severely violates the message classification standards, temporary control measures will be taken to ensure a premium experience for Huawei device users. |
| **Type 2: violation of laws and regulations** | Push Kit will not be available until the penalty order issued by the administrative regulatory authority is lifted. |
| **Type 3: poor user experience caused by violations of the specifications governing live view styles and use scenarios** **Violations of style specifications** · The live view message does not comply with the style specifications. **[Scenario](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/liveview-introduction) violations** · A live view message is not initiated by the user, and the user has no definite expectations regarding the content. · Live view messages are used in marketing, advertising, and other unapproved scenarios. · There is a discrepancy between the actual use case of a live view message and that approved in the application. | The app must complete the rectification within 3 calendar days upon receipt of the violation notification and provide feedback on the rectification results. Failure to do so will result in the revocation of the live view message permission of the corresponding scenario. **NOTE** When submitting the rectification feedback, please refer to the [Rectification Commitment Letter](#rectification-commitment-letter). |
| **Type 4: violation of the regulations on scenario-specific message permission usage** **[Text-to-speech message](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-send-extend-noti)** · Using the messages in unapproved scenarios. · Using the capability to start the main process of your app. · Serving users of other apps or providing the capability to irrelevant parties. **[In-app call message](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-voip)** · Using the messages in unapproved scenarios. · Preventing the system from entering sleep mode after service completion. · Serving users of other apps or providing the capability to irrelevant parties. **[Badge update message](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/push-send-badge)** · Using the messages in unapproved scenarios. · Significant discrepancy between the badge number and the actual number of in-app messages. | The app must complete the rectification within 7 calendar days upon receipt of the violation notification and provide feedback on the rectification results. Otherwise, the relevant scenario-specific message permission will be disabled. **NOTE** When submitting the rectification feedback, please refer to the [Rectification Commitment Letter](#rectification-commitment-letter). |

#### Rectification Commitment Letter

When submitting the rectification feedback, you must provide a Rectification Commitment Letter **bearing the official seal of the company that released the non-compliant app**, with the following specific content:

To: Huawei Software Technologies Co., Ltd.

Our app (app name: ***; ID/bundle name: ***; version: ***), was penalized on **(year)-**(month)-__(day) during the use of Push Kit/Live View Kit due to _______(violation).

We hereby confirm that the following corrective measures have been taken in response to the violation:

Issue 1: ***

Rectification:

Issue 2: ***

Rectification:

Rectification completion date: **(year)-**(month)-__(day)

We hereby promise to comply with applicable legal requirements. During the use of Push Kit/Live View Kit, we have carefully read and agree to comply with the applicable agreements, including the HUAWEI Push Service Agreement and the Push Kit Integration Specifications/Live View Design Specifications. In the event of any further violation of applicable laws, regulations, or the aforementioned agreements, we agree to accept any disciplinary actions taken by Huawei against this app and us in accordance with the platform rules, and shall independently bear all issues and responsibilities arising from the app. If any losses are caused to Huawei, its affiliates, partners, or any other third parties, we will be fully liable for and compensate the losses.

This letter serves as our confirmation and guarantee.

XXX (company/developer)

MM DD, YYYY

#### Violation Penalty Appeal

According to the violation handling rules, if an app has committed any violations, its corresponding push permissions may be affected.

If you disagree with the violation penalty imposed on your app, you can view the details of the penalty and submit an appeal within three working days upon receipt of the penalty notification (only three appeals are allowed for the same violation).

To view the violation penalty details, sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html), click **Development and services**, find and click your project, go to **Grow** > **Push Kit** > **Settings**, and click the button following **Project status** for details.

Your appeal will be assessed based on its justification, the authenticity of the supporting documents, and the impact of the violation. We will communicate the outcome to you. If your appeal is approved after review, the penalty may be mitigated at the discretion of the reviewing body.

If you have any questions, please send an email to hwpush@huawei.com. We will respond within five working days. Please check your email regularly.
