---
title: "Managing Attribution Policies"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/appgallery-attribution-strategy
fileName: appgallery-attribution-strategy
lang: en
section: "Guides and API references > Guides > Application Services > AppGallery Kit > App Attribution Service > Preparations"
updated: "2026-12-02 11:49:36"
---
# Managing Attribution Policies

Through attribution policy management, you can use the cloud platform of the app attribution service to maintain distribution platforms that can participate in attribution, set attribution priorities, configure attribution windows, and define attribution nodes. This enhances the flexibility and scalability of attribution capabilities, catering to diverse attribution needs.

**Partners with the developer role can perform the following operations on the attribution policy management page:**

Add, edit, view, and delete an attribution policy. An attribution policy takes effect immediately after being created and is valid for 24 hours.

Choose **Attribution policy management** on the left. On the displayed page, you can maintain attribution policies based on dimensions like promoted apps and conversion events. Each policy is specifically configured for a specific promoted app under your account.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7f/v3/6ydvibJdTDOnB-gHleZYMQ/en-us_image_0000002800270234.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=C51A1F8627A1EDDD2CE5030FC0DC19583B4406A2BA2C9BFD9E125694CBF27B30)

Use the slider to enable or disable a record.

#### Adding an Attribution Policy

On the **Attribution policy management** page, click **New**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9e/v3/7q7mhACNSYO3Jkhe_cbtuA/en-us_image_0000002800110302.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=C3400D63270C7D2F5FE729C8EDF06727973D62AA0A457EFFBBD5E04D652C4339)

The related parameters are described as follows.

| Parameter | Description | Remarks |
| --- | --- | --- |
| Attribution policy name | Mandatory. Enter an attribution policy name in the text box. A maximum of 30 characters can be entered. | _ |
| Promoted app | Mandatory. Select one or more options. Value range: names of all promoted apps registered under the attribution role. The options include only HarmonyOS apps. | If there are multiple promoted apps, you can enter a keyword to search for the apps. |
| Conversion Events | Optional. You can select zero or multiple options. Value range: all valid standard conversion events, and valid custom conversion events under this promoted app. | You can use the search box to find conversion events by name and filter events by type. |
| Attribution window | Mandatory. Enter a number, based on the dimensions of promoted apps and conversion events. Value range: (0,180], in days. Default value: **7**. | _ |
| Post-activation attribution | Optional. Enable or disable this function. By default, this function is enabled. | _ |
| Post-activation attribution window | Mandatory. Enter a number. This parameter is visible only after **Post-activation attribution** is enabled. Value range: (0,180], in days. Default value: **7**. | _ |
| Attribution model | Mandatory. Select an option from the drop-down list box. **Note:** Currently, only **Last attribution** is supported. | _ |
| Attribution priority | Attribution priority. The priorities of all distribution platforms are listed. Edit the priority as needed. Click **+** to add rows for configuring attribution priorities for different distribution platforms. Adjust the priorities of selected platforms using the up and down arrows, or remove the current priority using the **x** button. Each priority level can be configured for multiple distribution platforms (no limit), but each distribution platform can only have one priority. Value range: [1,10], which is the same as the maximum number of distribution platforms. A smaller value indicates a higher priority. | _ |
| Distribution platform | Optional. Select zero or multiple options. By default, this parameter is left empty. Value range: valid distribution platforms registered with the app attribution service. | Use the search box to filter results based on distribution platform names and select the desired results. |

A maximum of 20 attribution policies can be created. That is, a maximum of 20 attribution policies can take effect at the same time.

#### Editing an Attribution Policy

On the **Attribution policy management** page, click **Edit** on the right.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/bjClEcI_Qq6wxJJ6G5CppA/en-us_image_0000002828550197.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=20135315DC521AFE7054B78050928D2724C6299A9A215668FD6D00BE563D5842)

After the editing is complete, click **OK** to make the modification take effect. If you click **Cancel**, the original record will remain unchanged.

#### Viewing an Attribution Policy

On the **Attribution policy management** page, click **View** on the right.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/da/v3/5kd2hJN4TFq3SUfQGPEnvQ/en-us_image_0000002828670127.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=C1B24B47A1E75062488F678E7C5665AECE8012ECF4AF7B26FA0CEC92A2BF4547)

You can click **Edit** to go to the editing page, or click **Cancel** to close the current page and return to the list page.

#### Deleting an Attribution Policy

On the **Attribution policy management** page, click **Delete** on the right.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/46/v3/_nQDGVy8Q7iUBMR8Stwu3g/en-us_image_0000002800270236.png?HW-CC-KV=V1&HW-CC-Date=20261205T130455Z&HW-CC-Expire=31536000000&HW-CC-Sign=FF1A5551D2B6CD75F843611FB1AB6715DD1DB0A8432CC16C1A1D8D42DC4B1CA8)

If you click **OK**, the record will be marked as deleted. A deleted record can only be viewed.

Operations such as adding, editing, viewing, and deleting a record do not need to be approved. Successfully adding or editing a record will automatically enable it. Use the slider to enable or disable a record. Once a record is deleted, it will be marked as deleted.
