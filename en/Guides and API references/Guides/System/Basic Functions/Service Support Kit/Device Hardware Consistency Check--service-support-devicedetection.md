---
title: "Device Hardware Consistency Check"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/service-support-devicedetection
fileName: service-support-devicedetection
lang: en
section: "Guides and API references > Guides > System > Basic Functions > Service Support Kit"
updated: "2026-12-02 11:52:42"
---
# Device Hardware Consistency Check

#### Use Cases

Enterprise apps can integrate the device hardware consistency check capability to enable automated testing in recycling scenarios. For example, in a trade-in activity, store personnel can use a testing app and call this capability to check the screen, battery, and motherboard of the used device. The testing results directly serve as a key basis for the valuation and recycling decisions. Note that the device must remain connected to the Internet during the testing process to ensure real-time data acquisition and result accuracy.

#### Constraints

- Integration constraints: This capability is available only to enterprises engaged in the second-hand electronics recycling services. Eligible enterprises must hold a valid second-hand electronics recycling qualification and sign the data sharing agreement (DSA).
- Usage constraints: During the testing process, the devices must remain connected to the Internet.
- Required permissions: The ohos.permission.DETECT_DEVICE permission is required. This capability is available only to certain partner enterprise apps with this permission. For details about how to apply for the required permission, please refer to Requesting Restricted Permissions.

#### API Description

For details about the APIs, please refer to the [API Reference](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicesupport-api-devicedetection).

| API | Description |
| --- | --- |
| getDeviceComponentVerificationDetails(): Promise<DeviceComponentVerificationResult> | Obtains the device hardware consistency verification result. This API uses a promise to return the result. |

#### Development Procedure

1. Import the required module.
  ```
  import { BusinessError } from "@kit.BasicServicesKit";
  import { deviceDetection } from "@kit.ServiceSupportKit";
  ```
2. Call [DeviceComponentVerificationResult](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicesupport-api-devicedetection#componentverificationdetail) to define the device hardware information.
  ```
  // Create and initialize a result object.
  let result: deviceDetection.DeviceComponentVerificationResult = {
      componentDetails: []
  }
  ```
3. Call [getDeviceComponentVerificationDetails](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/servicesupport-api-devicedetection#devicedetectiongetdevicecomponentverificationdetails) to obtain the device hardware consistency verification result.
  ```
  try {
      // Receive the consistency verification result.
      result = await deviceDetection.getDeviceComponentVerificationDetails();
  } catch (error) {
      // Capture exceptions.
      const err: BusinessError = error as BusinessError;
      console.error('enter into getDeviceComponentVerificationDetails catch, code is: ' + err.code + ' message is: ' + err.message);
  }
  ```
