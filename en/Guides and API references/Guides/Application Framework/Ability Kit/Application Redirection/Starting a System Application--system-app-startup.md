---
title: "Starting a System Application"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/system-app-startup
fileName: system-app-startup
lang: en
section: "Guides and API references > Guides > Application Framework > Ability Kit > Application Redirection"
updated: "2026-12-02 11:49:59"
---
# Starting a System Application

This topic describes how to start a system application. It also lists the supported redirection capabilities of system applications.

#### Methods of Starting a System Application

In addition to the methods described in the preceding topics (for example, using **openLink** to start a specified application or using **startAbilityByType** to specify an application of the specified type), you can use the following methods to start a system application:

- **Using Picker Components**
  System applications like Camera, Files, and Contacts provide **Picker** components, which allow your application to leverage their common functions without applying for permissions, for example, accessing resource files of users.
  An application starts a system-level **Picker** component (such as **DocumentViewPicker**, **PhotoViewPicker**, or **ContactsPicker**). The user selects files, photos, or contacts on the component, and the application obtains the result returned by the component. For example, an audio player can obtain the path of the audio file selected by the user via **AudioViewPicker**, and play the audio clip.
  The system-level **Picker** components have been pre-authorized. When using such a component, you can temporarily access the corresponding resources without requesting the permissions. For example, before accessing a user's image, an application normally needs to request user authorization. However, by using **PhotoViewPicker**, the application can directly access the image selected by the user.
  A system-level **Picker** component is implemented by an independent system process.
- **Using Specific APIs**
  System applications like Settings, Phone, and Calendar provide certain APIs, through which your application can directly redirect users to them.

#### Capabilities That Support Redirection to System Applications

#### Settings

Currently, the following screens in Settings can be directly opened:

- **Permission setting**: When an application uses [requestPermissionsFromUser()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-abilityaccessctrl#requestpermissionsfromuser9) to display a dialog box to request certain permissions from the user and the user rejects the request, the application cannot use this API to open the dialog box again. However, it can call [requestPermissionOnSetting](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-abilityaccessctrl#requestpermissiononsetting12) to display a permission setting dialog box.
  For details about how to display the permission setting dialog box, see [Requesting User Authorization for the Second Time](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/request-user-authorization-second). The sample code in this topic applies to all permissions in the [application's permission groups](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/app-permission-group-list). You only need to replace the corresponding permission names. Here are some common scenarios:
  - Displaying the location permission setting dialog box
  - Displaying the camera permission setting dialog box
  - Displaying the image and video permission setting dialog box
  - Displaying the music and audio permission setting dialog box
  - Displaying the contacts permission setting dialog box
  - Displaying the calendar permission setting dialog box
- **Notification management**: When an application uses [requestEnableNotification()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notificationmanager#notificationmanagerrequestenablenotification10) to display a dialog box for notification authorization and the user rejects the authorization, the application cannot use this API to open the dialog box again. However, it can call [openNotificationSettings()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-notificationmanager#notificationmanageropennotificationsettings13) to display a notification management dialog box.
- **Network management**: When an application needs to connect to a network through WLAN, it can call [openNetworkManagerSettings()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-settings#settingsopennetworkmanagersettings18) to display a WLAN settings dialog box.

#### AppGallery

[AppGallery Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/store-introduction) allows you to open an application details page through the [loadProduct()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/store-productviewmanager#productviewmanagerloadproduct) API, App Linking, and other methods. For details, please refer to [Displaying the App Details Page](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appgallery-productview-loadproduct).

#### Wallet

[Payment Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/payment-introduction) provides the [requestPayment](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/payment-paymentservice#requestpayment) API to implement one-off payment and payment with contract signing.

#### Phone

[Telephony Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/telephony-overview) provides [makeCall()](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-call#callmakecall7), which allows users to jump to the dialing screen, where the number to dial is displayed.

#### Calendar

[Calendar Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/calendarmanager-overview) provides [addEvent](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-calendarmanager#addevent), which allows users to create a schedule.

#### Contacts

[Contacts Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/contacts-intro) provides the Contacts Picker, which is used to start the Contacts application and read contact data. For details, see [Contact Selection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/contacts-intro#contact-selection-with-picker).

#### Maps

[Map Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-introduction) provides the map picker, which supports [place details display](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-location-details), [location selection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-location-selecting), and [administrative division selection](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/map-location-division).

#### Camera

- Photo and video taking: Camera Kit provides the camera picker for taking photos and videos.
- Code scanning: Scan Kit provides the code scanning picker, which can invoke the camera to scan codes on the default UI.
- Card recognition: Vision Kit provides the card recognition picker, which can invoke the camera to recognize various cards and extract card information.
- Document scanning: Vision Kit provides the document scanning picker, which can invoke the camera to take photos of documents and convert them into high-definition scanned copies.

#### Files

[Core File Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/core-file-kit-intro) provides the DocumentViewPicker and AudioViewPicker.

- The DocumentViewPicker is used to access and save documents in the public directory. For details, see Selecting Documents and Saving Documents.
- The AudioViewPicker is used to access and save audio files in the public directory. For details, see Selecting Audio Clips and Saving Audio Clips.

#### Gallery (Media Library)

[Media Library Kit](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-overview) provides the PhotoViewPicker for accessing and saving images or video files in the public directory. For details, see [Selecting Media Assets Using Picker](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-photoviewpicker) and [Creating a Media Asset Using SaveButton](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/photoaccesshelper-savebutton).

#### Sample Code

- Starting the System Camera
