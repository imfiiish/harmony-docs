---
title: "Managing Data Processing Locations"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-data-location-0000002277923065
fileName: agc-help-data-location-0000002277923065
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Managing a Project"
updated: "2026-04-09 09:04:09"
---
# Managing Data Processing Locations

#### Introduction

Some AppGallery Connect services may require you to specify a location for them to process your app and user data.

If you do not specify a data processing location for a specific service, the service will process your app and user data at the default data processing location that you set for your project.

The following table lists the services for which you need to set a data processing location and describes related policies.

| Service | Allow App Access to All Enabled Locations | Allow App Access Only to the Default Location | Automatically Delete Cloud-Side Data When a Location Is Disabled | Automatically Delete Cloud-Side Data When the Default Location Is Changed |
| --- | --- | --- | --- | --- |
| Auth Service | √ | - | - | - |
| App Linking | √ | - | Dynamic link configurations and other indicators will not be deleted. | Dynamic link configurations and other indicators will not be deleted. |

As described in the preceding table, cloud-side data will automatically be deleted and cannot be restored when **the default data processing location is changed** or **an enabled data processing location is disabled** for some of the services. Because of this, you are advised not to perform such operations. If such operations are inevitable, evaluate the consequence first and back up related data in advance.

#### Supported Data Processing Locations

AppGallery Connect provides the following locations for you to enable:

- China
- Germany
- Russia
- Singapore

#### Setting Rules

Take the following into consideration when selecting a data processing location (including setting the default data processing location for a project):

- Compliance with relevant laws and regulations, including but not limited to the laws and regulations of the countries or regions in which your users are located, and the export and sanction laws and regulations of the United Nations, China, the United States, and other countries or regions.
- Distance between your users and the data processing location. The further the distance, the greater the network latency.

#### Setting Data Processing Locations

You can set data processing locations for a project in the following scenarios:

Scenario 1:

Set one or more data processing locations under **Project settings** > **Data processing location**. The procedure is as follows:

1. Sign in to AppGallery Connect and click Development and services.
2. Click the project for which you want to set data processing locations.
3. Go to Project settings > Data processing location, and click Edit.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1a/v3/vnSlmLs2QPyaHhKlY3Cn3Q/en-us_image_0000002351494820.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=46FAE186AF43CB6C4A1BF88B1317BB284BA568EF1941900B6DD67C8EA18C50EA)
4. Read the message on the top, select one or more data processing locations in the Enable column, and set one as the default data processing location in the Set as default column.
  - Only an enabled data processing location can be set as the default data processing location.
  - When there is only one enabled data processing location, you must set it as the default data processing location.
  - After enabling multiple data processing locations, you can process your app and user data at these locations.
5. Click Save.

Scenario 2:

When you enable a service for the first time, you can set one or more data processing locations. The procedure for setting data processing locations for Auth Service is as follows:

1. On the Auth Service page, click Enable Now.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/05/v3/9Vb22PzORaWQB2hnMGRr5A/en-us_image_0000002537099820.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=EC9AD8271573F353C189FB9F9BF6DE4180F2CF1780959188681DE6FD8505C227)
2. Read the message in the dialog box, select one or more data processing locations in the Enable column, and set one as the default data processing location in the Set as default column.
  - Only an enabled data processing location can be set as the default data processing location.
  - When there is only one enabled data processing location, you must set it as the default data processing location.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/-oOR1JJVRe2H_3KpB5Tpug/en-us_image_0000002351455558.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=883F43413FDC6AB9233A24DBFE0BC6AE10A43A7507B28C0CB8A681EB22D57D85)
3. Click OK.

#### Managing Data Processing Locations

To edit the settings, such as enabling or disabling a data processing location, or changing the default data processing location, perform the following steps:

1. Sign in to AppGallery Connect and click Development and services.
2. Click the project for which you want to change the data processing locations.
3. Go to Project settings > Data processing location, and click Edit.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/vbRuu_BfRtSYdUO7NRpSBA/en-us_image_0000002537260512.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=135C461E5F1D7C38C48441318AC36CD8BE7BEA1A4257C32F54F25ECBAA9C67AF)
4. On the Data processing location tab page, you can:
  - Enable a data processing location in the Enable column and then click Save.
  - Disable an enabled data processing location in the Enable column and then click Save. In the displayed dialog box, read the message, select the confirmation items, and click Continue. To cancel the change, click Cancel.
    - If you want to disable the default data processing location, set another location as the default one first and then disable the original default location.
    - When a data processing location is disabled, the cloud-side data of some services at that location will be deleted and cannot be restored, and apps in this project will not be able to access the affected services.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ff/v3/7NrSbQlGQIyLUhi-z9xuRQ/en-us_image_0000002351498116.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=89C0FBE36F204FDF3604F04D6F6FACDAA71472E4222BBEA001AC2B03C3267D19)
  - Change the default data processing location in the Set as default column and then click Save.
    - Before setting a new default data processing location, ensure that it has been enabled.
    - The interval for changing the default data processing location cannot be less than 1 hour.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e3/v3/ybh1rC1XQ3G2u_JZ-uZu2A/en-us_image_0000002351659040.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=BAC39E02DEA4B6877347AA96FFDE3A254B4B92A124621419CFC6C38B91B3CBD0)

1. (Optional) A dialog box will be displayed if you have changed the default processing location. Read the content in the dialog box, confirm and select the operation items, and click Continue. To cancel the change, click Cancel.
  Changing the default data processing location will result in the following consequences:
  - For services that work only at the default data processing location, their cloud-side data will be deleted and cannot be restored.
  - Released versions of apps in this project may fail to access services provided via the data processing location.
  - After changing the default data processing location, you need to enable services that are available only via the default data processing location again. You do not need to enable services that support multiple data processing locations again after changing the default data processing location.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8d/v3/Lx1Vm-4aTqqV1jvRm0OL9Q/en-us_image_0000002385184101.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=2EAD8B63EFAD47C976CE923EE20F825623EE379FFB9F49D914E566B749767F7C)

#### Viewing the Settings

After setting a data processing location for your project, you can view the setting on the **Data processing location** tab page under **Project settings**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b2/v3/0alKVD7RQZq4EzL_smU0Wg/en-us_image_0000002351665368.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=188B14AEB7CD39CCEA92AEA2218B8B7D08DFEB782D9459F721CE3BFD1E8565BA)

#### Managing the Policies

AppGallery Connect provides two data processing location policies for services:

- Manually manage and specify data processing locations: For services that support multiple data processing locations, your app can access all enabled locations.
- Allow apps to access only the default data processing location: For services that support a single data processing location, your app can access only the default location.

You can go to **Project settings** > **Data processing location** > **Data processing location policies** to view the data processing location policies for services that you enabled, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/Znl5r9iMR42yALryoWMlnw/en-us_image_0000002568020733.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=51B574DD683F5BF9EBF7D65CDC3D129FF697F5B85C3DCF0BB4820B31E598CBA7)
