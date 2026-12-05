---
title: "Logs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-log
fileName: ide-ohpm-repo-log
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool"
updated: "2026-12-03 06:51:46"
---
# Logs

Like any web app, ohpm-repo comes with a built-in logger that defines four log types.

#### Access Log – access.log

An access log contains the operation time, server IP address, operation source, operation result, and requested API or static resource. A maximum of 180 access logs can be stored.

#### Operation Log – operate.log

An operation log contains the operation time, log level, operator (**userId**), terminal IP address (**ip**), operation resource (**resource**), operation method (**event**), and operation result (**result**). A maximum of 180 operation logs can be stored.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7d/v3/oGa0AFWnR8C2S-Q7cthaLg/en-us_image_0000002792863556.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=2CEA4E622BE892C2A5A6C9A5A44652CD8592B4AB0701C09994438B7EFF3B0F43)

**Operation method (event)**: When an operation is performed on the ohpm-repo management page, a piece of operation data is generated in the **operate.log** file. The operation method indicates the name of the method involved in this operation. For example, **login** indicates the login operation, and **analyzePackage** indicates the package parsing operation performed during upload.

| No. | Event | Description |
| --- | --- | --- |
| 1 | generateAccessToken/deleteAccessToken | Generates or deletes an AccessToken item. |
| 2 | login/logout | Logs in or out. |
| 3 | publish/batchPublish/unPublish/batchUnPublish | Publishes, unpublishes, or batch publishes/unpublishes resource packages. ohpm-repo 6.0.1 and later versions support batch publishing of resource packages. |
| 4 | addGroup/deleteGroup | Adds or deletes an organization. |
| 5 | updateGroup | Updates an organization. |
| 6 | addMember/deleteMember | Adds or deletes an organization member. |
| 7 | addAdminMember/deleteAdminMember | Adds or deletes an organization administrator. |
| 8 | addPublicKey/delPublicKeyById | Adds or deletes a public key. |
| 9 | addRepo/updateRepo/deleteRepo | Adds, updates, or deletes a repository. |
| 10 | analyzePackage | Parses an uploaded package file. |
| 11 | uploadPackage | Uploads a file. |
| 12 | getPackageSizeLimit | Gets the maximum size of a package. |
| 13 | addUplink/deleteUplink | Adds or deletes an uplink item. |
| 14 | updateUplink | Updates an uplink item. |
| 15 | updateUplinkProxy | Updates the uplink proxy. |
| 16 | addUser/updateUser/delUserByUserId | Adds, edits, or deletes a user. ohpm-repo 6.0.1 and later versions support user editing. |
| 17 | changePassWord | Changes the password of a user account |
| 18 | resetPassWord | Resets the password of a user account |
| 19 | changeRole | Changes a user role (administrator or non-administrator). |
| 20 | register | Registers an account. |
| 21 | resetKey | Resets the system key. |
| 22 | addPackagePermissionOwner/deletePackagePermissionOwner/transferPackagePermissionOwner | Adds, deletes, or changes a package owner. |
| 23 | addPackagePermissionMaintainer/deletePackagePermissionMaintainer | Adds or deletes a package maintainer. |
| 24 | addPackagePermissionVisitor/deletePackagePermissionVisitor | Adds or deletes a package trustlist user. |
| 25 | editPackageReadPolicy | Sets the package visibility. |

#### Run Log – run.log

A run log contains the operation time, log level, and log information. A maximum of 30 run logs can be stored. Run logs define log levels: all, trace, debug, info, warn, error, fatal, mark, and off.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e0/v3/8QV8JznjTAWyftGg5mocaQ/en-us_image_0000002821823465.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=16E62EC7C9A920C8CDBFFDC293E7ED2B403109C8A0C4895F681FAD38E94C0295)

#### Run Error Log (repoError.log)

When ohpm-repo is running, all error logs generated in the **run.log** file are recorded in the **repoError.log** file. The **repoError.log** file is a collection of error logs. The log printing levels are the same as those of the **run.log** file.

#### Download Error Log

When a package fails to be downloaded from the repository, the repository generates an error log and records it in the **downloadfailure** table in the database. When the SFTP storage service is configured for ohpm-repo, an error log is generated and saved when the package fails to be downloaded from any SFTP service. Each log has a **handled** flag. If the value of **handled** is **0**, the log has been processed. If the value of **handled** is **1**, the log has not been processed.

#### Log Storage Path

The default log storage path is **./logs**. If a relative path is used, it is resolved based on the ohpm-repo deployment root directory ([deploy_root](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#section49261233214)).

#### Log Printing Levels

You can set the printing levels of access, operation, and run logs in the configuration file. Only logs whose levels are not lower than the set level are printed. The log levels are all, trace, debug, info, warn, error, fatal, mark, and off in ascending order.

```
loglevel_run: info
loglevel_operate: info
loglevel_access: info
```
