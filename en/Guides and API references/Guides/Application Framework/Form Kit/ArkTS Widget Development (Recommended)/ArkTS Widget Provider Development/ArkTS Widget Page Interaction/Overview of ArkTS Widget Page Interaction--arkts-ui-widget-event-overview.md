---
title: "Overview of ArkTS Widget Page Interaction"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-event-overview
fileName: arkts-ui-widget-event-overview
lang: en
section: "Guides and API references > Guides > Application Framework > Form Kit > ArkTS Widget Development (Recommended) > ArkTS Widget Provider Development > ArkTS Widget Page Interaction"
updated: "2026-12-02 11:51:29"
---
# Overview of ArkTS Widget Page Interaction

ArkTS widgets provide page interaction capabilities, including page redirection between widgets and widget providers (such as applications), process startup of widget providers, and message transfer between widgets and widget providers. You can call [postCardAction](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-postcardaction#postcardaction-1) to implement a [dynamic widget](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-form-overview#dynamic-widget) and use [FormLink](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/ts-container-formlink) to implement page interaction of a [static widget](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-form-overview#static-widget). Both **postCardAction** and **FormLink** support router, message, and call events. The usage scenarios are as follows:

- [router event](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-event-router): used to redirect to a specified UIAbility, enabling the functionality of navigating from a widget to an internal application page after a widget is touched. For non-system applications, this redirection is limited to their own UIAbilities.
- [call event](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-event-call): used to launch a specified UIAbility to the background, after which the UIAbility can request the corresponding background continuous task to complete functionalities such as music playback.
- [message event](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/arkts-ui-widget-event-formextensionability): used to launch the [FormExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formextensionability), which then notifies the application via the [onFormEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-form-formextensionability#formextensionabilityonformevent) API callback, thereby fulfilling the functionality of passing messages to the application after a widget is touched.
