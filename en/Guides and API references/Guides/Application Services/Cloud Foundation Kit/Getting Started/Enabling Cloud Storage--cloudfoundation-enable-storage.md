---
title: "Enabling Cloud Storage"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cloudfoundation-enable-storage
fileName: cloudfoundation-enable-storage
lang: en
section: "Guides and API references > Guides > Application Services > Cloud Foundation Kit > Getting Started"
updated: "2026-12-02 11:48:58"
---
# Enabling Cloud Storage

You need to enable Cloud Storage before using it. If you have enabled it, skip this step.

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and click **Development and services**.
2. Click the project for which you need to enable Cloud Storage.
3. Go to **Serverless** > **Cloud Storage**. On the **Cloud Storage** page, click **Enable now**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5d/v3/pPxwMlhVSsiWslEEkVGLmg/en-us_image_0000002800270266.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=551352FF5A29D94C33EBED70314A7D34ABBA7C81926C663C009F518D928E8CDA)
4. On the page displayed, set **Storage instance** and **Default data processing location**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/VqRLo7UVTeOTG5T0Jhj6aw/en-us_image_0000002800110334.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=41D9D0982B362C40977088851C72F46B52D457C5518FD79CBF2A5DA948EC900A)
  | Parameter | Description |
  | --- | --- |
  | Storage instance | Storage instance name, which must: - Contain only lowercase letters, digits, and hyphens (-). - Start and end with a digit or letter. - Contain 3 to 57 characters. - Not be an IP address. - Not contain two or more consecutive hyphens (-). - Be globally unique and cannot be changed after being created. |
  | Default data processing location | Currently, you can [enable multiple data processing locations](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-data-location-0000002277923065#section154810363471) for Cloud Storage. You do not need to set this parameter if you have already set a data processing location for the project. |
5. Click **Next** and view the default security rule.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/Rygs-oO4QtC2IgS2VmoLJQ/en-us_image_0000002828550229.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=6583E080A84D23C5E2CBF6FF42D75741E90F477345E3EBBA2E567686ED245788)
  The default security rule allows authenticated users to perform all read and write operations. The security rule cannot be modified when you enable the service. After enabling the service, you can design a more appropriate security rule to protect your user data. For details about how to modify the security rule, please refer to [Security Rules](https://developer.huawei.com/consumer/en/doc/AppGallery-connect-Guides/agc-cloudstorage-securityrules-overview-0000001054966859).
6. Click **Finish**.
  After the service is enabled, AppGallery Connect will create a default storage instance for you, and its name is in the format Storage instance name configured in step 4-Five random digits and letters, for example, **bucket001-2wezr**.
7. If you have enabled multiple data processing locations, you can switch among these locations to facilitate management.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/0LYdiQpIT6inafebZVoo3w/en-us_image_0000002828670159.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=F9BBA2DFFF6F4F6C02257EFCCCBBB61172583A0D39991360165A7FC1C248B3F3)
