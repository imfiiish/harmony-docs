---
title: "Managing the Team Account"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-manageaccount-0000002306610129
fileName: agc-help-manageaccount-0000002306610129
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Managing Accounts"
updated: "2026-05-29 08:06:13"
---
# Managing the Team Account

When your company has multiple employees to maintain your app, allowing all of them to sign in as the account holder that has all permissions will cause a management disorder and security risks. In this case, you can create a team, invite other accounts to join it, and assign them appropriate roles and permissions.

#### Adding a Member Account

The account holder or other members with the **Manage users and access** permission (for details, please refer to [Roles and Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-rolepermission-0000002271930352)) can add other members to your team and assign one or more roles to each member.

1. Sign in to AppGallery Connect and click Users and permissions.
2. Go to Users > All users and click Add on the right.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/BoCZ4ncJT0-DSI8wc0lcoQ/en-us_image_0000002385983925.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=2265726227246E211365EDA108278AA8895DFA609BB747F8764BABA7A2E0CCF6)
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

1. In the Role, certificate, and profile permissions area, select roles from Role management to assign the roles and corresponding basic permissions to the current member.
  - Currently, one or more of the following roles can be configured for team members: Administrator, App administrator, Operations, Development, Finance, Customer service, Custom, and Legal affairs personnel.
  - Some roles' permissions may contain those of other roles. When you select a role of this type, other included roles will be automatically selected. For example, if you select Administrator, the App administrator, Operations, Development, Finance, and Customer service roles will be automatically selected. Roles that are automatically selected cannot be deselected.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0/v3/RryyZFlQS5WLfrV6hwqNAA/en-us_image_0000002550722502.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=E0AF0D71AC2960E341C9CB658E4CCE5DF87A7475F1AFD6E11AD2698991BD183E)
2. Customize permissions for Analysis and Reporting.
  You can only customize data permissions for the
  Analysis and Reporting
  permission group. Permissions in other preset permission groups cannot be changed.
  1. Click View permissions to view the basic permissions obtained by the assigned roles. For the mapping between roles and permissions, please refer to Roles and Permissions.
  2. Deselect or select permissions under Analysis and Reporting as required.
    If a role has the preset permissions of **Analysis and Reporting**, all permissions are selected by default, but you can reserve or delete some of them based on your needs.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/Nu2IqMoeQXe5GplDo0XXXg/en-us_image_0000002358241612.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=967B3B51546F8620A55EA1320058C97EDE2528182D71E42B50B6E2DC3D57D46A)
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
  - A member account can access the Certificates and Profiles menus under Certificates, app IDs, and profiles to request certificates and profiles only after the certificate and profile permissions are assigned to the member.
  - For details about the services and scenarios that different types of certificates and profiles apply to, please refer to Managing Certificates and Fingerprints and Managing Profiles.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/51/v3/sAYps3rmQumkmg8CSzaYVA/en-us_image_0000002581603493.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=D4A7E4FE80D0BFC3FEB3FCE4196431CD989064C4533754E60AFE1DFE8321AE41)
  The following table lists the operations that different roles can perform on certificates and profiles.
  | Category | Subcategory | Account Holder | Administrator | App Administrator | Development | Operations, Customer Service, Finance, and Legal Affairs Personnel | Operation |
  | --- | --- | --- | --- | --- | --- | --- | --- |
  | Release-type certificate | Release certificate, in-house release certificate, enterprise app release certificate, and binary certificate | Supported | Supported | Supported | Supported | Not supported | View, create, and download |
  | Supported | Supported | Supported | Not supported | Not supported | Delete |  |  |
  | Release-type profile | Release profile, in-house release profile, enterprise app release profile, and profile for app release on a specific device | Supported | Supported | Supported | Supported | Not supported | View, create, edit, and update |
  | Supported | Supported | Supported | Not supported | Not supported | Delete |  |  |
  | Debug-type certificate | Debug certificate | Supported | Supported | Supported | Supported | Not supported | View, create, delete, and download |
  | Debug-type profile | Debug profile | Supported | Supported | Supported | Supported | Not supported | View, create, edit, update, and delete |
  | Trial debug profile (created on the ACL permission request page) | Supported | Supported | Supported | Supported | Not supported | Create |  |

#### Editing the Project and App Permissions of a Member

1. Sign in to AppGallery Connect and click Users and permissions.
2. Go to Users > All users, find the member for whom you want to change the project and app permissions, and click Edit in the Operation column. The editing page is displayed.

1. You can assign project and app permissions to the member in the Project and app permissions area.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/7H6PKxFdT0esdT_mXQLt-Q/en-us_image_0000002391961613.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=85B753ED19114CACA07F878A29A6BEF29A1D8D69CD84C7E8DCCC79B03F80B9F2)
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

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a8/v3/O3CiAQ0OTm6gXYZ9PMQf4g/en-us_image_0000002583372441.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=20DAC8708FFB0711E57F1097F240BFC73FA651878EADBBEFBCBCE4BD16BC4F72)

#### Viewing Information About Other Team Members

If you are not the account holder, you can only [view the account holder information](https://developer.huawei.com/consumer/en/doc/start/teamaccount-0000001058696103#section1653425602818) on HUAWEI Developers.

1. Go to Users > All users. The list of all team members is displayed. You can view their HUAWEI IDs, nicknames, roles, app permissions, project permissions (all projects by default), and account expiration dates.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/13/v3/QyFrzpq_Tqq0Ck46F6OV3Q/en-us_image_0000002385941525.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=6F31C38D9628BE76DCE0D073C322C45E20008DC2A0B6171CE5C10D4F8F049113)
2. Click View details in the Operation column of a member to view the detailed information about their account, including their roles, project and app permissions, and notification permissions.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/kFTjvONLSxe5ol6d4_Er3A/en-us_image_0000002550846550.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=7F54FABD8CB8340A087248D4B21CC7965EBD44D06412AD8750E4AB165B43AA9E)
  To edit the member's account information, click **Edit** in the upper right corner. For details, please refer to [Editing Member Information](#section569243433414).

#### Switching Teams

If you have multiple team accounts, the team account that you visited last time will be displayed for you by default when you sign in to AppGallery Connect again. You can switch to another team account anytime.

1. Sign in to AppGallery Connect.
2. Click your account in the upper right corner. The account that you are using is marked with a check (√). You can click another account on the list to go to the management center of the account.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/d0DcA0T5QqGD7GDyZeky9g/en-us_image_0000002358241616.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=772D2A37977B499758C82E427F7DDFDC4F5FBE77F66143AC638F23F7E19737B0)
