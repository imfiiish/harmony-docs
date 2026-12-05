---
title: "Operation Log"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-operation-log
fileName: ide-ohpm-repo-operation-log
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool > Functions"
updated: "2026-12-03 06:51:56"
---
# Operation Log

The **Operation Log** page displays all operations performed on the ohpm-repo management page and logs recorded when commands including **publish**, **unpublish**, and **dist-tags** are executed using the ohpm CLI tool. The **Operation Log** page consists of two parts. The first part is the filtering criteria, and the second part is the data that meets the filtering criteria.

Operation logs are cleaned every other day. By default, operation logs generated within 100 days are retained. You can set the data retention period by setting the [operation_log_retention](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#li38847353322) configuration item in the **config.yaml** file.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/29/v3/1qsvltnYQgG3SXuK4xRatw/en-us_image_0000002792863530.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=5B872563362D5884830278A27EB01D422300903BBEE2290341913CAC71BDC768)

Data filtering: There are five types of data filtering for operation logs: user type, event type, operation type, operation time range, and user name of the operation object.

- User Type: There are two types of users: Admin User and Common User. If you select Common User, only the operation logs of the common user are displayed.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/37/v3/-RYI0Ul0R1qWff28dE2hpg/en-us_image_0000002793023492.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=289738EB446C9BE49540FFEBE1BAFA3DCF2E5D261BE538341711D8CA2D2283FD)
- Type Event: There are six event types, including User manage, Manage Repo, Package permissions, Cert Management, Organization Management, and System Setup. You can select an event type to filter logs.
  - For example, if Type Event is set to Add user in User manage, only the logs whose Type Event is Add user are displayed on the Operation Log page.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/20/v3/0s1F376aQuOuewLn3etNBQ/en-us_image_0000002792863534.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=F09C10F50920CD359FAFE59243D416291BAB16B06A9FB5DF153EAD0C8F43AB82)
  - For details about Type Event, see the following table. When a level-1 event type is selected, all level-2 and level-3 event types are automatically included. When a level-2 event type is selected, all level-3 event types are automatically included.
    | Level-1 Event Type | Level-2 Event Type | Level-3 Event Type |
    | --- | --- | --- |
    | User manage | Add user | - |
    | Editing a User |  |  |
    | Delete User | - |  |
    | Change User Role | - |  |
    | Reset User Password | - |  |
    | Manage Repo | Repo | Add Repo |
    | Delete Repo |  |  |
    | Update Repo |  |  |
    | Publish |  |  |
    | Batch Publish |  |  |
    | Unpublished |  |  |
    | Batch Unpublished |  |  |
    | Uplink | Update Uplink Proxy |  |
    | Add Uplink |  |  |
    | Update Uplink |  |  |
    | Delete Uplink |  |  |
    | Tag | Add Tag |  |
    | Update Tag |  |  |
    | Delete Tag |  |  |
    | Permission management | Edit Package Visibility |  |
    | Add Package Whitelist User |  |  |
    | Delete Whitelist User |  |  |
    | Package permissions | Add Package Owner | - |
    | Delete Package Owner | - |  |
    | Transfer Package Ownership | - |  |
    | Add Package Maintainer | - |  |
    | Delete Package Maintainer | - |  |
    | Cert Management | Certify | Add Public Key |
    | Delete Public Key |  |  |
    | Access Token | Create Access Token |  |
    | Delete Access Token |  |  |
    | Organization Management | Organization | Add Organization |
    | Update Organization |  |  |
    | Delete Organization |  |  |
    | Organization Member | Add Organization Member |  |
    | Delete Organization Member |  |  |
    | Organization Admin | Add Organization Admin |  |
    | Delete Organization Admin |  |  |
    | System Setup | Update oh-package.json5 Rule | - |
    | Reset System Secret Key | - |  |
    | update system security config | - |  |
  - Operation Result: Select Success or Failed for filtering. If you select Failed, the following information is displayed on the Operation Log page.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/HIi55JBEQ6COhip3d-AUpg/en-us_image_0000002821743441.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=E16333AD51FD0DCD02D27EDB823C4224C90D476E350544922BF94DEE6F18DCF0)
  - Operation time range: Select an operation time range for filtering. For example, if you set the time range to 2026-6-27 to 2026-7-4, the following information is displayed on the Operation Log page.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e5/v3/ExFvh5nISuGiU3gFawlayg/en-us_image_0000002793023504.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0EA8506B813DDE8D28CFC2C2F4B6351AC658C2CC98D08743FE010452FB57AF3)
  - User Name: Enter the user name of the operation object for filtering. For example, if you enter user, the following information is displayed on the Operation Log page.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/1v9-Cf3fQpOzEdgO03rk5A/en-us_image_0000002821743435.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=0343C1CCAC00E06D75E2DC65D92D550808E94D434ED96C59FCDC1FF886A9F2DD)
