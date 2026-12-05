---
title: "Managing the Team Account"
source: https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-manageaccount-0000001099996700
fileName: agc-help-manageaccount-0000001099996700
lang: en
section: "Listing, Distribution & Ops > Distribution > AppGallery Connect Help Center > Managing Accounts"
updated: "2026-05-29 08:10:09"
---
# Managing the Team Account

|  |  |
| --- | --- |
| When your company has multiple employees to maintain your app, allowing all of them to sign in as the account holder that has all permissions will cause a management confusion and security risks. In this case, you can create a team, invite other accounts to join it, and assign them appropriate roles and permissions. |  |

#### Adding a Member Account

The account holder or other members with the **Manage users and access** permission (for details, please refer to [Roles and Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-distribution/agc-help-rolepermission-0000001155345429)) can add other members to your team and assign one or more roles to each member.

1. Sign in to AppGallery Connect and click Users and permissions.
2. Go to Users > All users and click Add on the right.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c3/v3/MAwCeu8SSd6mI9Wuutep9Q/en-us_image_0000002352302596.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=EF97152EA3A1B11BBB03DBF946F6D69B1572F52EADAB67D52690D26764DD0865)
3. In the displayed dialog box, click Go to access the team account page on HUAWEI Developers to add team members.
  You can select the **Do not show again** check box, so next time when you click **Add**, you will be directly linked to the target page.

#### Editing Member Information

When a team member's responsibilities change, you can modify their information, including:

- Edit the role of a team member.
- Edit the project and app permissions of a team member.
- Edit other information about a team member.

Only the account holder and other members who have the **Manage users and access** permission can edit member roles.

#### Editing Role Permissions

1. Sign in to AppGallery Connect and click Users and permissions.
2. Go to Users > All users, find the member for whom you want to change the member's role permissions, and click Edit in the Operation column. The editing page is displayed.

1. In the Role, certificate, and profile permissions area, select roles from Role management to assign the roles and corresponding permissions to the current member.
  - Currently, one or more of the following roles can be configured for team members: Administrator, App administrator, Operations, Development, Finance, Customer service, Custom, and Legal affairs personnel.
  - Some roles' permissions may contain those of other roles. When you select a role of this type, other included roles will be automatically selected. For example, if you select Administrator, the App administrator, Operations, Development, Finance, and Customer service roles will be automatically selected. Roles that are automatically selected cannot be deselected.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/5653pogFTZyE1ffiYAlf9Q/en-us_image_0000002581443167.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=EA5D790C9BAABD1EEBCD0F5D428567170F207559C051F777457FE25EF7C08FBB)
2. Customize permissions for Analysis and Reporting.
  You can only customize data permissions for the
  Analysis and Reporting
  permission group. Permissions in other preset permission groups cannot be changed.
  1. Click View permissions to view the basic permissions obtained by the assigned roles. For the mapping between roles and permissions, please refer to Roles and Permissions.
  2. Deselect or select permissions under Analysis and Reporting as required.
    If a role has the preset permissions of **Analysis and Reporting**, all permissions are selected by default, but you can reserve or delete some of them based on your needs.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/_MkM1RufQy6pT1ufdXZG2A/en-us_image_0000002311037125.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=519DA25BE36B8ADBCFED14D32A854B6E11B5884BC50685FFB1480B10ECE4963F)
    If you edit a role before saving the custom permissions for **Analysis and Reporting**, the custom permissions will be reset.
3. Assign certificate and profile permissions to the member. Click Save in the upper right corner of the page to save the settings.
  By default, the
  Account holder
  and
  Administrator
  roles have all certificate and profile permissions, which cannot be deselected. When the
  App administrator
  or
  Development
  role is assigned to a member, the preset permissions can be adjusted as required. The following roles do not have certificate and profile permissions:
  Operations
  ,
  Customer service
  ,
  Finance
  , and
  Legal affairs personnel
  .
  During HarmonyOS app or atomic service development, a member account can access the **Certificates** and **Profiles** menus under **Certificates, app IDs, and profiles** to request certificates and profiles only after the certificate and profile permissions are assigned to the member.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/50/v3/R9IDUQe5QYmCF7puxBzuXA/en-us_image_0000002553009860.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=51ACCB1C94211F90B2E0E6B00A886B100CCCD7BDB823B8C4AFA520F6F644FA9E)
  The following table lists the operations that different roles can perform on certificates and profiles.
  | Category | Subcategory | Account Holder | Administrator | App Administrator | Development | Operations, Customer Service, Finance, and Legal Affairs Personnel | Operation |
  | --- | --- | --- | --- | --- | --- | --- | --- |
  | Release-type certificate | Release certificate | Supported | Supported | Supported | Supported | Not supported | View, create, and download |
  | Supported | Supported | Supported | Not supported | Not supported | Delete |  |  |
  | Release-type profile | Release profile | Supported | Supported | Supported | Supported | Not supported | View, create, edit, and update |
  | Supported | Supported | Supported | Not supported | Not supported | Delete |  |  |
  | Debug-type certificate | Debug certificate | Supported | Supported | Supported | Supported | Not supported | View, create, delete, and download |
  | Debug-type profile | Debug profile | Supported | Supported | Supported | Supported | Not supported | View, create, edit, update, and delete |

#### Editing the Project and App Permissions of a Member

1. Sign in to AppGallery Connect and click Users and permissions.
2. Go to Users > All users, find the member for whom you want to change the project and app permissions, and click Edit in the Operation column. The editing page is displayed.

1. You can assign project and app permissions to the member in the Project and app permissions area.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9f/v3/vwszIyRxQda-Yx6AeuINdg/en-us_image_0000002391959037.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=8A003D5941CE155A26A8E76587E0560D65D17D55842EED517DFF4DE9CED2F849)
  - Once you select a project, all apps and atomic services under this project are automatically displayed in the App text box. Also, if you select an app based on the app name or package name, the project to which the app belongs is automatically displayed in the Project text box. You can click the cross icon to delete the selected project or app.
  - Project permissions and app permissions are independent and do not affect each other.

#### Editing Other Information About a Member

You can [modify other information about a team member](https://developer.huawei.com/consumer/en/doc/start/mta-0000001059655998#section7307131332510), including nickname, email address, and permission expiration time.

#### Deleting a Member Account

After a member leaves your team, you will need to delete the member's account from the team. After the account is deleted, all data related to the account will also be deleted. Exercise caution when performing this operation.

Sign in to [HUAWEI Developers](https://developer.huawei.com/consumer/en/), click **Console** in the upper right corner, go to **Developer center** > **Team Account**, and [delete the member](https://developer.huawei.com/consumer/en/doc/start/mta-0000001059655998#section17616252142517).

#### Viewing Account Information

Team members can view their own and other members' information in AppGallery Connect.

#### Viewing Personal Information

Go to **Users** > **Personal information** to view your team account, roles, project and app permissions, and notification permissions.

You can also modify your notification permissions. Click **Save** to save the modifications.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3d/v3/xfjByJWIQKisPc4LOqjlfg/en-us_image_0000002550846702.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=E5AA4C64B559235400543D69EBC3FFC5178D603098BAFC22B75C238AC2B9E0C3)

#### Viewing Information About Other Team Members

If you are not the account holder, you can only [view the account holder information](https://developer.huawei.com/consumer/en/doc/start/teamaccount-0000001058696103#section1653425602818) on HUAWEI Developers.

1. Go to Users > All users. The list of all team members is displayed. You can view their HUAWEI IDs, nicknames, roles, app permissions, project permissions (all projects by default), and account expiration dates.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a3/v3/aefnq9alQbCm-2uxD_ykSg/en-us_image_0000002385921585.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=9908235EB9C03D128479F0C1F4349A5DA08B425E457980261A06059FAA6A8BDE)
2. Click View details in the Operation column of a member to view the detailed information about their account, including their roles, project and app permissions, and notification permissions.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/EgnoaJglTkGg5r_1lM7gtA/en-us_image_0000002552956416.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=33F53194D683B4D2395791D7AEAEF7D0056EC2ADEF9AEA345203AAD1EB85A6A9)
  To edit the member's account information, click **Edit** in the upper right corner. For details, please refer to [Editing Member Information](#section569243433414).

#### Switching Teams

If you have multiple team accounts, the team account that you visited last time will be displayed for you by default when you sign in to AppGallery Connect again. You can switch to another team account anytime.

1. Sign in to AppGallery Connect.
2. Click your account in the upper right corner. The account that you are using is marked with a check (√). You can click another account on the list to go to the management center of the account.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6a/v3/qUs5z4TeTFSreMHOK2E9yw/en-us_image_0000001260946069.png?HW-CC-KV=V1&HW-CC-Date=20261205T130700Z&HW-CC-Expire=31536000000&HW-CC-Sign=19F4479701BFF9EA70354DE2ED6ABDFA819E012A29FE76B316EF08ED1A161186)
