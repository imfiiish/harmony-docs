---
title: "Organization Management"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-organization
fileName: ide-ohpm-organization
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool > Functions"
updated: "2026-12-03 06:51:56"
---
# Organization Management

In ohpm, the package is named in the format of **@*<group>*/*<package_name*>** or **<package_name>**. *group* indicates the organization, and *package_name* indicates the package name. If you want to upload a package that contains an organization (for example, **@ohos/axios**), create the organization (for example, **ohos**) in ohpm-repo before uploading the package. When publishing a HAR or an HSP, you are advised to include the organization name in the package name (**package_name**) to facilitate management and identification of third-party libraries.

In ohpm-repo, only organization members can upload packages of the organization. If a package does not belong to any organization, subsequent version updates can be uploaded only by the first uploader of the package.

Organize manage

is used to manage organization information.

- On the Organize manage page of the administrator, the administrator can view information about all organizations and edit administrator information of any organization. In addition, you can add new organizations, search for existing organizations, and edit and delete managed organizations.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c1/v3/lHPLcaccRIyyzmEDNrm6rg/en-us_image_0000002793023510.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=BBD783B77DCF7F0B74B62B004EE44D9E57A82B79C930B8092712094C2FEBFEE8)

- On the Organize manage page for regular users, you can view only information about the organization to which the current user belongs, view and search for organizations, and edit and delete managed organizations.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/8EJfpdH3Q_a9caJoNnop7w/en-us_image_0000002821743443.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=0DE00F9935080ACBCA69A53F4850B1946FB9EDDD1827C29387E9759C8B8F7454)

1. Click Add. The permission of an administrator user is required. The Add organize dialog box is displayed. You can create an organization. The following figure shows the page effect.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/85/v3/Jb9tLyQLQEqI1z1mpcDmJg/en-us_image_0000002793023522.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=E851036F55C2B10FF114C7E7FEC8BDC32F62EFFE5F55FE7E199FAC7DD4220392)
2. Click Details to go to the organization details panel. There are three tab pages: Describe, package, and Members. The Describe tab page displays the basic information about the organization. The package tab page displays the information about all packages uploaded to the repository of the organization. The Members tab page is used by an administrator of an organization to manage members in the organization. You can enter a user name to add a member or remove a member from the organization.
  - **Describe**: displays basic information about an organization.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/11/v3/izRP0T7HRhevef-AAZlliA/en-us_image_0000002793023520.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=A4BBCFDE4C87437E622FB2AAEB26AEF51D068A75EC399553027868DFDE83DBA9)
  - **package**: displays information about all packages uploaded to the repository of the organization.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/MR8yRdy9RRK9s1zpvT3rxg/en-us_image_0000002793023538.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=60C35E58A1B0E8FE51850A7153EAD534B49F5AFA539AF7ED7D2CBCAEB8A17291)
  - Members
    : indicates the management of members in an organization by an administrator of the organization. The administrator can enter a user name to add a member to the organization or remove a member from the organization. An organization member has only the permission to view the organization member list.
    - Page of an organization administrator
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/g45YPUR7TvqZw8uFk0hPxQ/en-us_image_0000002821743477.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=A3CBCE94CF06CF994DE4FA14511F2334E9AB4DBE02609820E07CECF46DB23048)
    - Page of an organization member
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/6LAG3HW4QViSLM8VMxzrnA/en-us_image_0000002792863560.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=F994DDC3331F6E1F25084392E7DF873CEC6BB65FBF27539F76C9A707C2FD9506)
    - Click **Add member**. The permission of the organization administrator user is required. After entering the user name, the user can be added to the organization and become a member of the organization. New organization members are automatically granted maintainer permissions on all existing packages within the organization.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/FOPAeM1JTliToL_1iJLe_Q/en-us_image_0000002792863542.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=C67565F49EB95C9C2CABB51C7B595F0B9C69189B3A380722F699D3DDEA6AB2ED)
    - Click **delete** an organization member. The permission of the organization administrator user is required. If a member to be deleted is an organization administrator and there are no other organization administrators, the member cannot be deleted. An organization must have at least one organization administrator. When a regular member is removed from the organization, any maintainer permissions they held on the organization's packages will be revoked. When an organization administrator is removed, any owner permissions they had on the organization's packages will be revoked.
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2d/v3/wSojDts7SrGOjUFn03SAJA/en-us_image_0000002793023530.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=0383D41D0AA022AF9DFE9AAB61BC0FA37F608618BEED4058899546BDAB013837)

1. Click Edit organize. The permission of the organization administrator user is required. On the Edit organize panel, you can modify the name and description of an organization. If a package of the organization already exists in ohpm-repo (the number of components is not 0), the name cannot be modified.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/94/v3/CjEXhByESvKgKW1T3FaH5A/en-us_image_0000002792863526.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=207D4C92236C5A11DE3056369F1F2DCFA3C3C77DA5EDB5317A5BCFAAA2D46A3C)
2. Click Edit group admin. The organization administrator details page is displayed. The permission of an administrator user is required. The administrator user can view the administrator list of an organization, and add or delete organization administrators.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/79/v3/taiX3tVsQxCRuE590It7xQ/en-us_image_0000002793023502.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=3DC6F36C1C12A3173F31ACD32EF452034FA1658E1F351AC84937BE70E9B2DE0B)
  - Click Add group admin. Enter a user name to add the user as an organization administrator. New organization administrators are automatically granted owner permissions on all existing packages within the organization.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/L1reoQ9oSrWR8F6wFMuQDg/en-us_image_0000002792863538.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=CBB3CF295EC2026881D9BF40204F1C6B7C545A61F88FF43F3E35F800DC218243)
  - Click Delete. If there is only one organization administrator, they cannot be deleted. An organization must have at least one organization administrator. When an organization administrator is removed, any owner permissions they had on the organization's packages will be revoked.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/6mjNEa2KRjGvmesAb6Y_qQ/en-us_image_0000002821743481.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=22B93091E630FE4574EB7262D3D535821DF6CCE032FEF98924EC82302653712F)
3. Click Delete. If a package of the organization already exists in ohpm-repo (the number of components is not 0), the organization cannot be deleted.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e4/v3/9uCmUZi_Tlmq-yHwh00tQQ/en-us_image_0000002793023498.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=EBE7401DE10DF9EB1E6DA704FA84FB2B12B4FD67D7597C997C256924FD9DFCA9)
4. Click to search for an organization by organization name or organization administrator name.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3/v3/8lVsm9NlRhWOHPUJ-Lb_0Q/en-us_image_0000002821743465.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=479FCDEE37E830A9FD1E44279DEB9DAB2573D82A2B5C6EBCD9E602F5F0689AFE)
