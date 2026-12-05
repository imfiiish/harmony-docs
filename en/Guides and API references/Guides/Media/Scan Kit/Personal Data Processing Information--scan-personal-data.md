---
title: "Personal Data Processing Information"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scan-personal-data
fileName: scan-personal-data
lang: en
section: "Guides and API references > Guides > Media > Scan Kit"
updated: "2026-12-02 11:47:29"
---
# Personal Data Processing Information

In personal data processing, Huawei serves as the end user data processor, and you serve as the end user data controller. For appropriate and legal processing of personal data, the following are provided:

- List of personal data processed by Huawei
- Guidance for you to help end users control personal data

#### List of Personal Data Processed by Huawei

Last modified: June 25, 2024

| Personal Data | Purpose of Use | Retention Period |
| --- | --- | --- |
| Images submitted by users | - To read the image from the storage space in the scenario of scanning barcodes from images. - To take photos of barcodes in the scenario of scanning barcodes using the camera. | - Images read for processing do not need to be stored. - Images captured with a camera containing a barcode value do not need to be stored. |
| Texts submitted by users | To read the text from which a barcode image needs to be generated. | The text for generating a barcode image does not need to be stored. |
| Sensor information (acceleration sensor and light sensor) | The acceleration sensor is used to detect the device orientation, so as to adjust the orientation of the code scanning UI. The light sensor information is used to turn on the flash light in a dim environment, delivering a better experience of barcode scanning. The personal data is used only on the user device. | Sensor information does not need to be stored. |

#### Guidance for You to Help End Users Control Personal Data

- How to clear the end users' personal data
  Scan Kit APIs do not involve data storage.
- How to export the end user's personal data
  Scan Kit APIs do not involve data storage.
