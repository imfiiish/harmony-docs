---
title: "Managing Huawei Open Capabilities"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-open-capability-0000002465058093
fileName: agc-help-open-capability-0000002465058093
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later)"
updated: "2026-07-01 03:08:14"
---
# Managing Huawei Open Capabilities

Huawei provides various open capabilities for HarmonyOS apps or atomic services. You can select the desired capabilities for your app or atomic service.

Enable the required open capabilities before using them. Currently, there are two modes:

- Directly enable: If an open capability can be selected, you can directly enable it without submitting a request.
- Request to enable: If an open capability cannot be selected, it is not fully open and can be enabled only after your request is approved.

The open capability configuration will be written into the profile. Therefore, you are advised to configure the required open capabilities before requesting a profile. If you have changed the open capability configuration after requesting a profile, the original profile will become invalid and cannot be used for release. In this case, download the profile again.

1. Sign in to AppGallery Connect and click Development and services.
2. Find your target project in the project list and click the desired app or atomic service.
3. On the Project settings page, click the Manage open capabilities tab.
  If the **Manage open capabilities** tab is not displayed, create a new HarmonyOS app or atomic service.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/fCPEidicST2m58cSatCdMA/en-us_image_0000002587609790.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=1263DB4086296C3678B33F5F96194CA5D61E13657A1A205958B29F64B35C5BBC)
4. Enable the required open capabilities. Refer to the relevant development guide for the detailed capability configuration. The following is an example of the general configuration process.
  - If an open capability can be selected, you can directly enable it without submitting a request.
    In the **Capability switch** column, select the open capabilities you want to enable and click **Save** in the upper right corner. Map Kit is used as an example here. You can select multiple capabilities. The number of open capabilities with a status change (selected or deselected) cannot exceed 10 at a time.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e2/v3/oYt3W5ouRIi3Nq09y5AeiQ/en-us_image_0000002618117783.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=0F3E56526ABBC77C3AEA9EE018CC9793ADBD3DC405CEBA2CB5C89A8FBEF95D9B)
  - If an open capability cannot be selected, it is not fully open and can be enabled only after your request is approved.
    1. Take Push Kit's capability **Push text-to-speech messages** as an example. Click the **Request** button of the corresponding capability.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/kN0ZJfltTj2wGS9WOXgGHg/en-us_image_0000002618131683.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=34CCFC968A8B69A34EE68B211C956C9859E7BC04C3A89545E24CCD5862B37469)
    2. If the Prerequisites dialog box is displayed, the current open capability has certain restrictions. If you have confirmed that all conditions are met, click Next.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/67ZZxrKtQparVQG6ZPPjfw/en-us_image_0000002661603179.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=C2C05467E0E7B8234102131D29A736FEC79049AD747723CDE9BC7C9A5C307F3A)
    3. In the New request window, enter your request reason, upload the required attachment, and click Submit.
      The request UI and requirements may vary depending on the capability. Please follow the UI prompts.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/eEJvORamT7uYOo8fw9Ywvg/en-us_image_0000002618224729.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=97C798DE41B2C86289D28751F3013CA17F93898049A17C6B67F536B68D5E0A56)
    4. Go to the interaction center and check your request.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e6/v3/3V1viPZmTOCO52bA-Z0bUw/en-us_image_0000002588581664.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=2710C2C8D725C113F64649B42DA92B71E5B7BC61F4F89934C90D1823A7E8D543)
      On the **Manage open capabilities** page displayed, the **Request** button has changed to **Requesting**.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/L_9P-v_DQTW-841qZq-PIA/en-us_image_0000002587680698.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=EABC132DD256F81B93957D7FB66A30E5E337254D9BA2BE6D03F602FB8CC9C3FC)
      After your request is approved, the interaction center will send you a notification, and you will also receive an email notification. In addition, the **Requesting** button will change back to **Request**, and the corresponding capability will be automatically enabled.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0c/v3/_V5m5zoTQMaIerAfAqXrDw/en-us_image_0000002588737114.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=0B2C5269700B8CA3F9CFAA928B42E404EE322089E661BBF94CD4CA4F2B5C62C9)
      - To disable an open capability, deselect it and click Save. The number of open capabilities with a status change (selected or deselected) cannot exceed 10 at a time. After changing the capability switch status, you must download the profile again.
      - If an open capability consists of a primary capability and a sub-capability, you need to request the primary capability and sub-capability separately by referring to the preceding steps. Take Account Kit as an example. Account Kit is a primary capability, which contains multiple sub-capabilities, such as Obtain shipping address. Currently, the primary capability Account Kit is enabled for your app or atomic service by default in AppGallery Connect. You need to request the sub-capabilities yourself.
