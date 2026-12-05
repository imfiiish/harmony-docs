---
title: "Repository Management"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-depot-management
fileName: ide-ohpm-depot-management
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool > Functions"
updated: "2026-12-03 06:51:53"
---
# Repository Management

The repository management service manages repository information, including permissions of all packages in the repository, package publishing/unpublishing, and uplinks.

#### Managing Repositories

Since version 5.3.0, ohpm-repo supports multi-repository configuration and allows permission editing for each repository.

Repository permissions are divided into read and write permissions. When attempting to download, publish, unpublish a package, or edit package tags, a user must have both the corresponding repository-level permission and the [specific package-level permission](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-package-permission-management). Neither alone is sufficient.

| Repository Permission Type | Prerequisites | Available Operation | Typical Scenario |
| --- | --- | --- | --- |
| Read | 1. The target resource is publicly readable. 2. The target resource is authorized readable and the user has been added to the authorized read allowlist. | Downloading packages | Developers obtain dependencies. |
| Write | 1. The target resource is publicly writable. 2. The target resource is authorized writable and the user has been added to the authorized write allowlist. | Downloading packagesPublishing packagesUnpublishing packagesEditing package tags | Maintainers update the repository content. |

The **Repository manage** page displays the information about all owned repositories. You can perform the following operations:

1. Managing third-party packages in the repository
2. Editing repository information
3. Deleting a repository
4. Adding a repository

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/6c/v3/uzRtersmRm2IaOZkPcSd8A/en-us_image_0000002793023638.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=133D0864B1457B46F3C5446F5139C45CE3E7653B752A95C8D02CF13824991483)

#### Managing Third-party Packages

The **Manage ohpm warehouse's third-party packages** page consists of two main sections: **Permission management** and **On and off shelf**.

#### Managing Permissions

Since version 5.3.0, ohpm-repo supports package-level access permission configuration. System administrators can manage permissions for all packages in a repository, including configuring package visibility, allowlists, and managing owners. Packages can be searched by name using fuzzy matching.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/aa/v3/lRVhzxrQSpGoNjUPeJf2YA/en-us_image_0000002792863694.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=E5281E28A3FA7C9F05BF16C4FB236D38D1E5EE8B2BB80B7BE72C9B4AA6B2B786)

- Area 1: package visibility configuration area. The default value of Permission Type is Publicly Readable. When Permission Type is set to Authorization Readable, you can configure the allowlist in area 2. Publicly Readable: All users can download and view the package. Authorization Readable: Only users added to the read allowlist can download the package.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/9d/v3/G_gCABnSQgmVjKxNdt0c-w/en-us_image_0000002821743587.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=D8106A9EDBDA8D1BA52EF2DB2776064B197D49EB44A9E0DAB2FA5586C9FFDEE3)

- Area 2: allowlist configuration area. Users in the allowlist have the permission to download and view packages. Package owners and maintainers are automatically added to the allowlist and cannot be removed. You can click the Add user or Delete buttons to add a user to or remove a user from the allowlist.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/rMmlc8uuRdS6B1riCoxP5g/en-us_image_0000002793023644.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=96C1DA7142C927288483965A7DFB7E2A5E00E3A5C4159CB5086BAB1C7365D8F2)

- Area 3: owner management area. Package owners have permissions to download, publish, unpublish packages, and edit package tags. Owners can be added or deleted. A package must always have at least one owner; the last remaining owner cannot be deleted.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/3wN00G9BRe-LYKZVg2aIUg/en-us_image_0000002821823603.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=7A4198A2378D9D18AE2A245EA6CFC4E16D483BB85CFF00109D21A9799B41BDA7)

#### Publishing and Unpublishing Packages

Click the **Manage ohpm warehouse's third-party packages** button to enter the repository details panel, which displays all packages uploaded to ohpm-repo. This section includes uploading a single third-party package, uploading third-party packages in batches, unpublishing a single package, unpublishing packages in batches, and searching for third-party packages.

ohpm-repo 6.0.1 and later versions support batch upload of third-party packages.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/91/v3/TtRf6gj5ScqTB7UA-iymTQ/en-us_image_0000002793023660.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=649CC7B70BC8150EB41849F1454EFE88E5046DD7210511BBD0B8F1EB92E1D0F7)

- Area 1: package upload area. Click Upload package and select a local third-party package file to upload it to the repository. The following figure shows the page effect.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1e/v3/UW_0FsL0RwmVIMLsH0Bl8g/en-us_image_0000002792863716.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=D859DCBA1B61352C1E5801F6EA40555FFC46FC32682DF4E10D03361AF0C75CD8)
- Area 2: batch upload area. Click Batch Upload packages and select a local .zip file to upload it to the repository. The following figure shows the page effect.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/4b/v3/QmZ3OSW9TMCWoX7cBLrL7A/en-us_image_0000002792863700.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=9C6076E752EE2EB274E8208DF5BE768AE489E1EEFA6361BA644F0FE6E4BEAE07)
- Area 3: package unpublishing area. Click UnPublish on the right of a specified package and enter the reason for unpublishing to unpublish the package. The following figure shows the page effect.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b5/v3/XzoGdL16Sg-SHjsMeP4A7w/en-us_image_0000002821823599.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=FE78D4F4447380891B51F858A66CB2AAF9C6BBEB8920FF16CD3F71B19614C8C5)
- Area 4: batch unpublishing area. Select the check boxes on the left of the packages and click Batch unPublish to unpublish the selected packages. You can change the number of data items shown on each page at the bottom of the page to unpublish more packages in batches at a time.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/8Au4RGPBTHGzMxHxycrQEA/en-us_image_0000002792863682.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=F584127DE7B0AA205B2337F874A23BCBB0D71C228AA5483C3013249323F540AB)
- Area 5: data filtering area. Click the funnel icon next to the list title to filter package data, by name, version, publisher, author, publish time, and more. For example, to filter for packages whose name contains 3, whose version number is 2.0.0 or later, and whose publisher is accessToken1, the data filtering result is as follows:
  - **Name**: Search for packages by package name. Fuzzy search is supported.
  - **Version**: Search for packages by version number range. You can enter the minimum version number and maximum version number.
  - **Publisher**: Search for packages by publisher name. Fuzzy search is supported.
  - **Author**: Search for packages by package author. Fuzzy search is supported.
  - **PublishTime**: Search for packages by publish time range is supported.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/zuEzRb4rTNaKdeRjDorU4g/en-us_image_0000002821743619.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=19062394C94E9E435ED3CB2890B7959446459ACA9DBA72F57E94AE14830BE951)

#### Editing Repository Information

**ohpm-repo 6.0.0 or later**

Since ohpm-repo 6.0.0, the release policy settings have changed. You can set the release policies for standard versions and pre-release versions separately. For details about the definitions of standard versions (such as 1.0.0) and pre-release versions (such as 1.0.0-snapshot), see [Version Number Format](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-version-rules#section1340910343311).

Click the edit icon of a specified repository to enter its information editing page, where you can modify the name, uplink, read policy, authorized read allowlist, write policy, authorized write allowlist, release policy for standard versions, release policy for pre-release versions, and description of the repository.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/XH7iFmbJQe2BDbFbMzopTg/en-us_image_0000002793023652.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=AE77BBE7598D4EFCD0A8FBD304126B45FF81302FD9F09AE5CE6B5A9E6BF283AE)

- Name: name of the repository, which cannot be modified if the repository has published packages, or if an authorized read or write allowlist has been configured.
- Uplink: proxy repository address. You can select an option from the drop-down list. The options available are the uplink repositories configured in the uplinks panel of the repository management page.
- Read Policy: The options are Publicly Readable and Authorization Readable. When Read Policy is set to Publicly Readable, all users have the read permission on the repository, allowing them to access package information and download packages within the repository. When Read Policy is set to Authorization Readable, only users in the authorized read allowlist have the read permission on the repository. In this case, Authorization Readable Whitelist becomes available and must be configured, and Write Policy is automatically set to Authorization Writable and cannot be modified. The system administrators have read and write permissions to the repository by default.
- Authorization Readable Whitelist: must be configured when Read Policy is set to Authorization Readable. You can add users to the allowlist. A maximum of 200 users can be added. You can search for user names and add them one by one, or add user names in batches by separating them with commas (,).
- Write Policy: The options are Publicly Writable and Authorization Writable. When Write Policy is set to Publicly Writable, all users have the write permission on the repository, allowing them to download, publish, unpublish packages, and edit package tags within the repository. When Write Policy is set to Authorization Writable, the Authorization Writable Whitelist configuration item is displayed. Only users in the allowlist have the write permission on the repository. Users with the write permission have the read permission by default. The system administrators have the read and write permissions on the repository by default.
- Authorization Writable Whitelist: must be configured when Write Policy is set to Authorization Writable. You can add users to the allowlist. A maximum of 200 users can be added. You can search for user names and add them one by one, or add user names in batches by separating them with commas (,).
- Standard Version Release Strategy: The options are Disable Redeploy and Allow Redeploy. This policy applies only to standard versions. In the Disable Redeploy mode, if you try to publish the same package version to the repository repeatedly, the system displays an error message indicating that this version of the third-party library already exists. This ensures the uniqueness of package versions. In the Allow Redeploy mode, you can publish the same package version repeatedly. The new package will overwrite the old one. This mode is applicable to scenarios where continuous updates are required. You can select a proper publishing policy as required. The overwriting operation is irreversible. Exercise caution when performing this operation.
- Pre-release Version Strategy: The options are Disable Redeploy and Allow Redeploy. This policy applies only to pre-release versions. In the Disable Redeploy mode, if you try to publish the same package version to the repository repeatedly, the system displays an error message indicating that this version of the third-party library already exists. This ensures the uniqueness of package versions. In the Allow Redeploy mode, you can publish the same package version repeatedly. The new package will overwrite the old one. This mode is applicable to scenarios where continuous updates are required. You can select a proper publishing policy as required. The overwriting operation is irreversible. Exercise caution when performing this operation.

**Versions earlier than ohpm-repo 6.0.0**

Click the edit icon of a specified repository to enter its information editing page, where you can modify the name, uplink, read policy, authorized read allowlist, write policy, authorized write allowlist, publishing policy, and description of the repository.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/TZ1M7geiQviRg2gakjI4Xw/en-us_image_0000002793023682.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=E9E319E67778A6BA72BD844FB801FDF8594D80AB3454868280F5FF35ACAF4450)

- Name: name of the repository, which cannot be modified if the repository has published packages, or if an authorized read or write allowlist has been configured.
- Uplink: proxy repository address. You can select an option from the drop-down list. The options available are the uplink repositories configured in the uplinks panel of the repository management page.
- Read Policy: The options are Publicly Readable and Authorization Readable. When Read Policy is set to Publicly Readable, all users have the read permission on the repository, allowing them to access package information and download packages within the repository. When Read Policy is set to Authorization Readable, only users in the authorized read allowlist have the read permission on the repository. In this case, Authorization Readable Whitelist becomes available and must be configured, and Write Policy is automatically set to Authorization Writable and cannot be modified. The system administrators have read and write permissions to the repository by default.
- Authorization Readable Whitelist: must be configured when Read Policy is set to Authorization Readable. You can add users to the allowlist. A maximum of 200 users can be added. You can search for user names and add them one by one, or add user names in batches by separating them with commas (,).
- Write Policy: The options are Publicly Writable and Authorization Writable. When Write Policy is set to Publicly Writable, all users have the write permission on the repository, allowing them to download, publish, unpublish packages, and edit package tags within the repository. When Write Policy is set to Authorization Writable, the Authorization Writable Whitelist configuration item is displayed. Only users in the allowlist have the write permission on the repository. Users with the write permission have the read permission by default. The system administrators have the read and write permissions on the repository by default.
- Authorization Writable Whitelist: must be configured when Write Policy is set to Authorization Writable. You can add users to the allowlist. A maximum of 200 users can be added. You can search for user names and add them one by one, or add user names in batches by separating them with commas (,).
- Deploy Policy: The options are Disable Redeploy and Allow Redeploy. In the Disable Redeploy mode, if you try to publish the same package version to the repository repeatedly, the system displays an error message indicating that the third-party library already has this version. This ensures the uniqueness of the version. In the Allow Redeploy mode, you can publish the same package version repeatedly. The new package will overwrite the old one. This mode is applicable to scenarios where continuous updates are required. You can select a proper publishing policy as required. The overwriting operation is irreversible. Exercise caution when performing this operation.

#### Deleting a Repository

You can click the delete icon to delete the selected repository. Deletion is prohibited if the repository contains published packages, or if it is the last remaining repository.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8a/v3/Eks_eRpAQ--LAZQYU6aZ3w/en-us_image_0000002821743601.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=D16D438D9389E40648013DF392C464E82405246FA14FAC90D70539E98F8FEE4A)

#### Creating a Repository

**ohpm-repo 6.0.0 or later**

You can click the **+** icon to create a repository. During creation, you can edit the name, uplink, read policy, write policy, release policy, and description of the repository. **Read Policy** defaults to **Publicly Readable**, **Write Policy** defaults to **Publicly Writable**, **Standard Version Release Strategy** (such as 1.0.0) defaults to **Disable Redeploy**, and **Pre-release Version Strategy** (such as 1.0.0-snapshot) defaults to **Disable Redeploy**. A maximum of 20 repositories can be created.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/sdhJfebXTk6wfcP9yMufbg/en-us_image_0000002821823629.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=E2EDBCF8D856FD6E3DA76C46B6904D3D68BAA9276CB5F8586786066F53F729A5)

**Versions earlier than ohpm-repo 6.0.0**

You can click the **+** icon to create a repository. During creation, you can edit the name, uplink, read policy, write policy, release policy, and description of the repository. **Read Policy** defaults to **Publicly Readable**, **Write Policy** defaults to **Publicly Writable**, and **Deploy Policy** defaults to **Disable Redeploy**. A maximum of 20 repositories can be created.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2e/v3/u3QIKDq-TM-lkXeLlTodGA/en-us_image_0000002821823585.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=371734DBB5A19C40CD54A51F8822DC68A0EEFAB1DCA312B424B4AD6DA1E90E62)

#### Using Uplinks

The uplinks function allows the current repository to obtain all packages of its configured uplink repository. When you request a third-party package from the current repository and the package does not exist in this repository, the package is downloaded from the configured uplink repository. If a proxy is required for accessing the uplink repository, configure the required proxy information. The **uplinks** page is shown in the figure below.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a4/v3/OAS0Pi65Q6mZCetSBDe_3A/en-us_image_0000002821743577.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=F65A75C88A293FF525EF4F755F1F2775221B56DAEC5D67E7F47CD679175830A2)

1. Click Add to create an uplink repository. After adding an uplink repository, you must go to Repository manage > Warehouse > Edit to apply the configuration so that this function takes effect. Only one uplink repository can be configured for ohpm-repo at a time. You are advised not to set the uplink repository address to the address of another ohpm-repo instance. This prevents lookup loops where repository A's uplink is set to repository B and repository B's uplink is set back to repository A.
  Since ohpm-repo 6.0.1, an uplink certificate verification switch is added and enabled by default. When this function is enabled, the system verifies the server certificate of the HTTPS uplink address. You need to configure a trusted CA certificate in advance via **uplink_ca_files** in the **config.yaml** file. For details, see [uplink](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_uplink). If this function is disabled, certificate verification is skipped.
  The following figure shows the page effect.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/NamQVN-qSwmCzs8Qmx027A/en-us_image_0000002821743597.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=344A6A14D65987C43D1FF92F689A5B1D116D3E6BCA15004463BF40140CCF44E3)
2. Click Edit to modify the configured uplink repository information, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5/v3/a3gvs7mSR5yKAVI1FpDO4g/en-us_image_0000002792863686.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=ACA6230060FF4D3B1F2AD8A01F4A89EDE4ED30C5502D4B874CFCCEC23852224D)
3. Click Delete to delete the configured uplink repository, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8e/v3/9XZZplwpSi-6MPaIdTtliQ/en-us_image_0000002792863672.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=316B3CF03E9F853E1F9537960C17F76D9BEF738123D2E870B7BC82DAC7CC2CF7)
4. ohpm-repo may need to access the configured uplink repository through a proxy. Therefore, ohpm-repo provides the proxy function. Click Config proxy to add proxy information, as shown in the following figure.
  **HttpProxy** and **HttpsProxy** are related to the uplink repository address, not to the protocol of the proxy server being set up. If the uplink repository address uses the HTTP protocol, configure the proxy via **HttpProxy**. If the uplink repository address uses the HTTPS protocol, configure the proxy via **HttpsProxy**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b9/v3/xGLMy6gLSS6bEvW8bZXI1Q/en-us_image_0000002793023674.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=3A13C65DCF8375BC56D3D383572B197AD67844BB59BCB0817914EF031A9BB0EB)
