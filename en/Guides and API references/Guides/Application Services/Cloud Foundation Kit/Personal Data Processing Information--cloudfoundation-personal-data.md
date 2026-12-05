---
title: "Personal Data Processing Information"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cloudfoundation-personal-data
fileName: cloudfoundation-personal-data
lang: en
section: "Guides and API references > Guides > Application Services > Cloud Foundation Kit"
updated: "2026-12-02 11:48:23"
---
# Personal Data Processing Information

In personal data processing, Huawei serves as the end user data processor, and you serve as the end user data controller. For appropriate and legal processing of personal data, the following are provided:

- List of personal data processed by Huawei
- Guidance for you to help the end user control personal data

#### List of Personal Data Processed by Huawei

Last modified: June 3, 2024

| Personal Data | Processing Purpose | Retention Period |
| --- | --- | --- |
| (Optional) HUAWEI ID information | If you provide HUAWEI ID information during the initialization of Cloud Foundation Kit, such information will be contained during the access to cloud APIs and will be used for resource access control. | The device side does not store any information, while the information on the cloud will be retained until: - The end users or you proactively delete the data. - You proactively delete the entire project. |

#### Guidance for You to Help the End User Control Personal Data

- How to clear the end user's personal data
  - The end users or you proactively delete the data.
    - To delete user data from Cloud Storage, call StorageBucket.deleteFile.
    - To delete user data from Cloud DB, call DatabaseZone.delete.
  - You proactively delete the entire project.
- How to export the end user's personal data
  N/A
