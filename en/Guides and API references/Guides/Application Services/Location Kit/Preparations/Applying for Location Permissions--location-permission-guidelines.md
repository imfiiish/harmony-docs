---
title: "Applying for Location Permissions"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/location-permission-guidelines
fileName: location-permission-guidelines
lang: en
section: "Guides and API references > Guides > Application Services > Location Kit > Preparations"
updated: "2026-12-02 11:48:28"
---
# Applying for Location Permissions

#### Scenario

Before using the system capabilities of Location Kit, check whether your application has been granted the permission to access the device location information. If not, your application needs to obtain the permission from the user.

The system provides the following location permissions:

- **ohos.permission.LOCATION**: used to obtain location accurate to meters.
- **ohos.permission.APPROXIMATELY_LOCATION**: used to obtain location accurate to 5 kilometers.
- **ohos.permission.LOCATION_IN_BACKGROUND**: used to obtain location while the application is running in the background.

For the permission requirements of Location Kit APIs, see [@ohos.geoLocationManager (Geolocation Manager)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-geolocationmanager).

#### How to Develop

1. Declare the required permission in your application's configuration file. For details, see [Requesting User Authorization](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/request-user-authorization).
2. If your application needs to access the device location when running in the foreground, declare the location permission as described in the following table.

| Permission | Declarable or Not | Location Accuracy |
| --- | --- | --- |
| ohos.permission.APPROXIMATELY_LOCATION | Yes | Location accurate to 5 kilometers. |
| ohos.permission.APPROXIMATELY_LOCATION and ohos.permission.LOCATION | Yes | Location accurate to meters. |

1. If your application needs to access the device location when running in the background, declare the location permission as follows:

If your application needs to access the device location when running in the background, also request for a continuous task of the LOCATION type in addition to the permission declared in step 2.

For details about how to request for a continuous task, see [Continuous Task](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/continuous-task).

#### Sample Code

- Location information
