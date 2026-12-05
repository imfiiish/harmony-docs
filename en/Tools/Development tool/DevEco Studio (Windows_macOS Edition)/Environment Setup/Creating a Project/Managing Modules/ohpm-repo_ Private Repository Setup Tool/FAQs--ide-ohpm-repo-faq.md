---
title: "FAQs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-faq
fileName: ide-ohpm-repo-faq
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool"
updated: "2026-12-03 06:51:49"
---
# FAQs

#### Obtaining and Upgrading ohpm-repo

- Obtain the latest ohpm-repo tool package from the Download Center.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/80/v3/iye4pBFRTfmMlnxfXkzBKQ/en-us_image_0000002793023554.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=4C2405F9DF9B3D2E1DC57B7F2C2DB572DFE855A9A9A2F5366DBAE2D82641602B)
- Upgrading ohpm-repo: Before the upgrade, back up data. For details, see Version Upgrade.

#### Modifying the Configuration File After ohpm-repo Is Started and Making the Modification Take Effect

- Version 1.0.1: Stop the current ohpm-repo service, modify the configuration file in the conf directory in the root directory of the decompressed ohpm-repo package, and run the start command again.
- Version 1.1.0: Stop the current ohpm-repo service, modify the configuration file in the conf directory in the deployment root directory, and run the start command again.
- Version 2.*X*.*X*: Stop the current ohpm-repo service and perform differentiated processing based on whether the configuration file is specified during the previous ohpm-repo startup.
  - A configuration file is specified when you run the install command: Find the specified configuration file, modify the file content, run the install command again to specify the modified configuration file, and then run the start command to start ohpm-repo.
  - No configuration file is specified when you run the install command: The configuration file in the conf directory in the decompressed package is used by default. In this case, modify the default configuration file, run the install command without specifying the configuration file, and then run the start command to start ohpm-repo.

#### ohpm-repo Deployment Directory and ohpm-repo Decompression Directory

- **ohpm-repo decompression directory**: **<*binary_root*>**. It is the root directory where the ohpm-repo tool package is decompressed and stores the content of the decompressed ohpm-repo package.
- **ohpm-repo deployment directory**: **<*deploy_root*>**. This directory stores data generated during ohpm-repo running, including configuration files, log files, and encryption components. The configuration method of the ohpm-repo deployment directory varies according to the version.
- - ohpm-repo 1.0.1: The ohpm-repo deployment directory cannot be customized. Only the default path can be used.
- ohpm-repo 1.1.0: When running the ohpm-repo start or ohpm-repo deploy command, you can set the --deploy_root parameter to specify the deployment directory of ohpm-repo. If this parameter is not configured, the default directory is used.
- ohpm-repo 2.X.X:
  - Method 1: Set the --deploy_root parameter in the configuration file to specify the deployment directory of ohpm-repo and run the ohpm-repo install command for the setting to take effect.
  - Method 2: Run the ohpm-repo deploy command to deploy multiple instances. You can set the --deploy_root parameter to specify the deployment directory of ohpm-repo. If this parameter is not configured, the default directory is used.
  Default path of the ohpm-repo deployment directory:
  - Windows: ~/AppData/Roaming/Huawei/ohpm-repo
  - Linux or macOS: ~/ohpm-repo
  Do not place the ohpm-repo deployment directory and the ohpm-repo decompression directory in the **same directory**.

#### ohpm-repo Permission Management

#### Account Permissions: System Administrator and Regular User

1. **Account registration**
  There are two types of accounts registered with ohpm-repo: user and administrator. When ohpm-repo is started for the first time, an administrator account is created by default. The account name is **admin** and the password is **12345Qq!**.
  - Click Register on the ohpm-repo management page to add a user.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bc/v3/UtCWKuU9S0i9-bQNjgzAIA/en-us_image_0000002793023570.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=05632C5F74F7A7B2F0C64BFD8C6117A82117C8C55E19013B66186AD3A8B1F6AA)
  - Log in with any administrator account, and you can add users and manage existing users (such as editing user information, deleting users, changing user types, and resetting passwords) on the ohpm-repo user management page.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/34/v3/ktZR-JB6T0SdfihBi9lcVg/en-us_image_0000002792863592.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=460471FEB1AA707CD3D298B99788DF0DF1A850C0C6131C2A24F0616EF00187E5)
2. Account permission description
  - System administrator: Multiple system administrators are allowed.
    - User management: Create a user, edit user information, edit the user type, and change the types and passwords of other users.
    - Repository management: Edit repositories, manage third-party packages (packages can be directly published on the ohpm-repo management page), edit the uplink repository, and configure proxy information.
    - System setting: Add the oh-package.json5 check rules, reset system key, and add the anonymization configuration.
    - Organization management: View information about all organizations, edit or delete managed organizations, and edit the administrators of all organizations.
    - Operation log: All user operations can be recorded.
    - Authentication management: Support public and private key authentication and access token authentication.
    - Package permission management: Configure fine-grained permissions for individual third-party packages, including setting package owners, maintainers, and viewers.
  - Regular user: Multiple regular users are allowed.
    - Organization management: View the list of organizations to which the user belongs, and edit or delete the managed organization information.
    - Authentication management: Support public and private key authentication and access token authentication.
    - Package permission management: Configure fine-grained permissions for individual third-party packages, including setting package owners, maintainers, and viewers.

#### Organization Permissions: Organization Members and Organization Administrators

1. Creating an organization and editing organization permissions
  - Adding and deleting an organization: Log in to the system as a system administrator. On the Organize manage page, click Add to create an organization. The current system administrator becomes the administrator of the organization by default. Click Delete to delete an organization.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/12/v3/Hb2RUYd6RNil0j3E-5GRmQ/en-us_image_0000002821743505.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=C8CF7FDE96C31F505892552E6A85CC5D586BC9DA4A3229F45AA2F2B7E4710BB9)
  - Adding and deleting an organization member: Log in to the organization administrator account. On the Organize manage page, click Details of the target organization. On the Members tab, click Add member to add a member to the organization or click Delete to delete a member from the organization.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fe/v3/xpQkkEDwSZaZA7MmzkhCjg/en-us_image_0000002821823503.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=79BC78B9463FE9CC28EE6F6063C98318B19626CCC17ADF4098AFA1E4873E195B)
  - Adding and deleting an organization administrator: Log in to the system as a system administrator. On the Organize manage page, click Edit for the target organization. On the organization administrator editing page, click Add group admin to add an organization administrator or click Delete to delete an organization administrator.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/58/v3/uv8FfyX3RLynJL9deil8xg/en-us_image_0000002793023562.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=3998EE3D55444721A2250B2C21DDBEE481ABA88784812AA7D8DDF296FC9E8967)
2. Organization permission description
  - Organization user: Multiple organization users are allowed.
    - Package upload: Third-party packages with the organization can be uploaded.
    - Package removal: Third-party packages uploaded by members can be removed.
  - Organization administrator: Multiple organization administrators are allowed.
    - Package upload: Third-party packages with the organization can be uploaded.
    - Package removal: Packages uploaded by all members of an organization can be removed.
    - Organization editing: Edit the organization to which the administrator belongs, delete the organization, and change the permissions of the organization administrator.
    - Organization member editing: Add or delete organization members.

#### Managing Permissions for Uploading and Uninstalling Packages

Third-party packages can be classified into packages that belong to an organization and packages that do not belong to any organization. You can use ohpm-repo and the ohpm CLI tool to upload and remove packages.

- Uploading and removing packages using repository management on the ohpm-repo management page: Only the system administrator has this permission. For organization package management, system administrators can publish and unpublish all packages within their organization. For non-organization package management, system administrators can publish and unpublish all non-organization packages (note: only a single user can upload all versions of non-organization packages).
- Uploading and removing packages using the ohpm CLI tool: When configuring the .ohpmrc file, the authentication information identifies a unique user regardless of whether public/private key authentication or access token authentication is used. The user can upload and remove all packages from the organization to which the user belongs and upload and remove all packages that do not belong to any organization.

#### Metadata and Third-Party Package Data Management of ohpm-repo

#### Introduction to Metadata and Third-Party Package Data

The ohpm-repo data consists of two parts:

- Metadata: user data generated during the running of ohpm-repo and description of the uploaded package. You can configure storage by using the db option in the configuration file.
- Third-party package data: After ohpm-repo is started up, the third-party packages are released to ohpm-repo through the ohpm-repo management page and ohpm CLI tool. You can configure storage for package file data of the third-party packages by using the store option in the configuration file.

#### Storage Modes of Metadata and Third-Party Package Data

- Metadata can be stored in local files (FileDB) and MySQL databases (MySQL).
- Third-party package data can be stored in local files (file storage), SFTP servers (SFTP storage), and custom plug-ins (custom storage, including various cloud storages).
  Storage methods for metadata and third-party package data cannot be paired arbitrarily. The compatibility rules and supported ohpm-repo versions are shown in the figure below.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/zvc9kohWSfa9wJIY1FaGMg/en-us_image_0000002821823491.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=AC9A1330B0F7EFB73F1B5D05CE0FE7B09C6F5AC7891811CBBDFD5B274725653D)
  If the storage locations of metadata and package data need to be changed, you can follow the data migration guide to change the storage locations.

#### ohpm-repo Authentication Modes

When ohpm-repo runs commands that need to modify ohpm-repo database content, such as **publish**, **unpublish**, and **dist-tags**, read-write permission is required.

In ohpm-repo 5.0.5 and later versions, if ohpm-repo does not support anonymous access, when ohpm-repo runs the **install**, **info**, and **update** commands, the read permission is required; ohpm needs to correctly configure the read-write or read-only AccessToken information through the AccessToken authentication or customized AccessToken authentication method.

#### Authentication Modes

- Certificate authentication: The encrypted SSH certificate is embedded for identity authentication. A password is required to obtain read-write permission.
- Access token authentication (for connecting to user data in the database): Access token is a new authentication mechanism introduced in ohpm-repo 2.1.0, which requires ohpm CLI 1.6.0 or later. You can generate a token via the ohpm-repo interface and configure it to the configuration file of the ohpm client. When interacting with ohpm-repo, the client automatically attaches a token for identity authentication, achieving password-free authentication. Configure the read-only AccessToken to obtain the read permission, or configure the read-write access token to obtain the read and write permissions.
- Customized access token authentication (for connecting to custom user data): Access token is a new authentication mechanism introduced in ohpm-repo 2.3.0 (which requires the ohpm CLI tool of 1.8.0 or later). If you do not want to store user data in the configured db storage path, you can implement a custom authentication plugin to connect to the custom user data. The validity of the access token is authenticated by the customized user data. Configure a read-only AccessToken to gain read permissions, and configure a read-write AccessToken to gain read/write permissions.

#### publish/unpublish/dist-tags Command Fails to Be Executed Using Certificate Authentication

- Symptom: The error message "ERROR: Publish failed, detail: The "key_path" is empty - configure "key_path" in the .ohpmrc file" is displayed.
- Cause analysis: The certificate authentication parameters are not correctly configured.
- Solution:
  - Ensure that the public and private key files generated by the ssh-keygen tool are in pairs.
  - Ensure that the public key information is configured on the ohpm-repo management page and parameters such as publish_id, publish_registry, and key_path are configured in the .ohpmrc configuration file of ohpm.

#### When Certificate Authentication Is Used and the ohpm publish XX.har Command Is Executed on the Git Bash Terminal to Publish Packages to ohpm-repo, the Error Message "The content of private key in the key_path error" Is Displayed

- Symptom: When the ohpm publish command is executed on the Git Bash terminal, the error message "The content of private key in the key_path error" is displayed, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/0b/v3/u_DJMhb4RlyZwHzCL4tQMA/en-us_image_0000002793023526.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=986933CD4D17B52A6B2600987CD61527AED647CF4CDC66FA95E03825C300D3F1)
- Cause analysis: When the ohpm publish command is used to upload a package, if SSH certificate password authentication is used, the program must read the password entered by the user through the TTY stream. If the Git version is too early, the Git Bash carried in the Git will be lost. As a result, the TTY stream is lost.
- Solution:
  - Method 1: Download and install the latest version of Git from the Git official website, and use the Git Bash terminal carried in the latest version to perform operations.
  - Method 2: Add the git-bash.config file to the etc directory in the current Git installation directory and add the MSYS=enable_pcon configuration to the git-bash.config file. Open the Git Bash terminal again and run the ohpm publish command.

#### publish/unpublish/dist-tags Command Fails to Be Executed Using Access Token Authentication

- Symptom: The error message "ERROR: Publish failed, detail: The "key_path" is empty - configure "key_path" in the .ohpmrc file" is displayed.
- Cause analysis: The access token is not correctly configured or the current tool version does not support this function.
- Solution:
  - Upgrade ohpm-repo and ohpm to ohpm-repo2.1.0 and ohpm 1.6.0 or later, respectively, as the access token function is supported by these versions.
  - If access token is incorrectly configured in the .ohpmrc file, perform the following steps:
    - Add //<ip>:<port>/repos/ohpm/:_auth=<token> to the .ohpmrc configuration file of the OHPM client.
    - //<ip>:<port>/repos/ohpm/ indicates the publish registry URL without the protocol name, and <*token*> indicates the generated token.
    - Use the ohpm client to run commands such as publish.

#### Publishing an In-App HSP to ohpm-repo

1. If you want to publish HSPs in an application to ohpm-repo, ensure that the software of the specified version is installed.
  - ohpm-cli: version 1.3.0 or later
  - DevEco Studio: version 4.1.0 or later
  - ohpm-repo: version 1.1.0 or later
2. The HSPs in an application cannot be directly published to ohpm-repo. You must convert them into .tgz files and upload them to ohpm-repo.
3. You can obtain the .tgz files in either of the following ways:
  - If DevEco Studio is used, click Release to obtain the .tgz package. For details, see Developing a Dynamic Shared Package.
  - If you have obtained the .hsp and .har files of a package, run the tar command in the directory where the two files are located to generate the .tgz file.
    ```
    // Pack the libhsp.har and libhsp.hsp files to generate the libhsp.tgz file.
    tar -czvf libhsp.tgz libhsp.har libhsp.hsp
    ```

#### Errors Reported During Execution of ohpm-repo Commands

#### When the ohpm-repo install or ohpm-repo start Command Is Executed, the Error Message "server install failed: YAMLException: bad indentation of a mapping entry" Is Displayed

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/64/v3/7rihWVG7RXSmMnWrog6DhA/en-us_image_0000002821823485.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=BA04276EB41F74FB3072ABE84C688B35DF3851FD1BBCAEC3D5A70F1A691E37CC)

The indentation format configured in the **config.yaml** configuration file of ohpm-repo is incorrect, and the specific line where the error occurs will be indicated in the error message.

#### After the ohpm-repo <command> Command Is Executed, an Error Message Is Displayed, Indicating That ohpm-repo Does Not Exist or <command> Does Not Exist

- ohpm-repo does not exist: The path of the bin directory in the directory where the ohpm-repo tool package is decompressed is not configured in the system environment variable path. You must manually add it to the system environment variable, or go to the bin directory and prefix the command with ./ to run it, for example, ./ohpm-repo *<command>*.
- <command> does not exist: Check whether the current ohpm-repo version is 2.X.X. Some commands, such as install and remove_instance, exist only in versions later than 2.0.0.

#### After ohpm-repo Is Started, No Information Is Displayed or the Page Cannot Be Opened When You Access the ohpm-repo Management Page Based on the listen Value in the Configuration File

- Possible cause 1: The browser is incompatible with ohpm-repo. After ohpm-repo is started, the ohpm-repo management page is not displayed. The possible cause is that the browser used by the current user is incompatible with ohpm-repo. Download the browser of the latest version and enter the listen value again.
- Possible cause 2: The ohpm-repo service is not started. Run the ohpm-repo install and ohpm-repo start commands to start the ohpm-repo service.
- Possible cause 3: The address for accessing the ohpm-repo management page is incorrect. Enter the listen value configured in the ohpm-repo configuration file config.yaml in the address box of the browser.

#### When the Domain Name and Port Number of Host A Are Used to Access the ohpm-repo Service Deployed on Host A from Host B, the Package Description Page Fails to Be Opened

- Symptom: The following error information is displayed:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/10/v3/OfcAVb6jSmqpY1Uzn2xqiQ/en-us_image_0000002821823505.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=729B0B92A52B4303EC23808A064755F72C46C4C711FAA45E1CF381F5949729F1)
- Cause analysis: The server parameter is not configured on the devices where ohpm-repo is deployed. As a result, the default server configuration is used, where host is set to localhost, making the service inaccessible from other devices.
- Solution: Modify the configuration file of host A where ohpm-repo is deployed and add the store.config.server configuration. You are advised to manually change the value of host to the IP address/domain name of the local host. For example, if the value of listen is 0.0.0.0:8088, set server to http://<*Local IP address/domain name*>:8088.

#### When ohpm-repo install Is Executed, the Error Message "fail to initialize encryption component: Error: invalid crypto component." Is Displayed

- Symptom: The following error information is displayed:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/75/v3/R4N4AInwQ7S7lCR1W5BI0g/en-us_image_0000002821823479.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=E9E7BB30CCD0E432EF79E29F225C54EE614288E44C31566E2DAA226BAA576FC2)
- Cause analysis: In the root directory deploy_root for ohpm-repo deployment, the meta file of the encryption component is damaged and invalid. In ohpm-repo, the uplink proxy address information and the public key information for certificate authentication are encrypted and stored using the meta encryption component.
- Solution:
  - If the problem is caused by version upgrade, obtain the meta file of the previous version and replace the meta file of the current version.
  - If the meta file is damaged due to other reasons, perform the following steps:
    1. Clear the content in the publickey and uplinkproxy tables in the database. (Back up the database before performing operations to prevent development from being affected by data deletion by mistake.)
    2. Delete the damaged meta file.
    3. Run the ohpm-repo install command again to generate a new meta file.
    4. On the ohpm-repo management page, reconfigure the uplink proxy information.
    5. On the ohpm-repo management page, reconfigure the public key data for certificate authentication.

#### An Error Is Reported When ohpm publish XX.har Is Executed to Publish Packages to ohpm-repo

#### Error: connect ECONNREFUSED ::1:8089

- Symptom: In the configuration file, the value of store.config.server is http://Localhost:8089, and the value of host is localhost. When ohpm executes the publish command, the following error message is displayed:
  ```
  ohpm ERROR request to http://Localhost:8089/repos/ohpm/Login failed, reason: connect ECONNREFUSED ::1:8089
  ```
- Cause analysis: Based on the listen value ::1:8089 at the end of the error message, localhost is resolved to ::1 instead of 127.0.0.1. This occurs because IPv6 takes precedence over IPv4, causing localhost to be resolved to ::1 (the IPv6 form of 127.0.0.1).
- Solution:
  - Method 1: Set the resolution priority of IPv4 to be higher than that of IPv6.
  - Method 2: Change the value of localhost in server to 127.0.0.1.

#### Error: The content of private key in the key_path error

- Symptom: When ohpm executes the publish command, the following error message is displayed:
  ```
  The content of private key in the key_path error.
  ```
- Solution: The entered password is incorrect. Enter the correct password or reconfigure the key.

#### Error: HttpCode 400 Group does not exist!

- **Symptom**: When ohpm executes the **publish** command, the following error message is displayed:
  HttpCode 400 Group does not exist!
- Solution: Some third-party packages contain the organization name. Only the user who releases a package can publish the package in the organization. The error information indicates that the third-party package has an organization name, but the organization has been not created. In ohpm, the package is named in the format of @<*group*>/<*package_name*>, where <*group*> indicates the organization name. Open the ohpm-repo management page and add an organization to publish the package.

#### Error: HttpCode 400 You are not a developer of the group!

- Symptom: When ohpm executes the publish command, the following error message is displayed:
  ```
  HttpCode 400 You are not a developer of the group!
  ```

- Solution: Some third-party packages contain the organization name. Only the user who releases a package can publish the package in the organization. The error information indicates that an administrator account has added the organization of the package, but the current account is not a member of the organization. In ohpm, package names follow the format @*<group>*/*<package_name>*, where *<group>* indicates the organization name. Identify the owner account of the organization *<group>*. Log in to the ohpm-repo management page with the owner account, go to the organization details page, and add the account that will publish the packages as a member of the organization. The member can then publish packages under the corresponding organization name.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/8f/v3/SwC6Tv6CRtaqpaXHAbO52A/en-us_image_0000002821823471.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=A7A17BBBDD6B86A2037DBFFF0FA8D1CD17264B50E5140BDC3830BDC523BFD81C)

#### Error "ohpm ERROR: HttpCode 404 Not Found"

- Symptom: When ohpm executes the publish command, the following error message is displayed:
  ```
  ohpm ERROR: HttpCode 404 Not Found
  ```
- Solution: publish_registry in the ohpm configuration file is incorrectly configured: The port is not configured or the path is incomplete. The correct configuration is as follows:
  ```
  publish_registry = http://localhost:8089/repos/ohpm
  ```

#### Error: Same ohpm package is exists!

- Symptom: When ohpm executes the publish command, the error message "Same ohpm package is exists!" is displayed.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/2b/v3/gMO1UATNSlayt9Jh_jcQaQ/en-us_image_0000002792863568.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=3157FD35E2EEA3857C80EAFA9C90D305A886805ED6D34FB682C4BE4929CC7B7E)
- Cause analysis: When upgrading a third-party library that does not belong to any organization, only the original user who published the package can perform the upgrade; ownership cannot be transferred to other users for upgrading.
- Solution: Upgrade a package as the original user that published the package. If different users need to upgrade an uploaded package, the package name must contain the organization name.

#### Error: Request Entity Too Large

- Symptom: When ohpm executes the publish command, the error message "Request Entity Too Large" is displayed.
- Cause analysis: When the Nginx is used as the reverse proxy server, the size of the sent package exceeds the value specified by client_max_body_size in the Nginx configuration. By default, the value is set to 1 (in MB) in the Nginx.
- Solution: Change the value of client_max_body_size in the Nginx to a size that matches the package to be released.

#### Error: The packageType is no equals the exists packageType!

- Symptom: When ohpm executes the publish command, the error message "The packageType is no equals the exists packageType!" is displayed.
- Cause analysis: The package to be uploaded is an .har package. An .hsp package with the same name already exists in the repository. The names of the .har package and .hsp package cannot be the same.
- Solution:
  - Method 1: Change the name of the package to be uploaded to a name different from that of the uploaded .hsp package.
  - Method 2: Remove all uploaded .hsp packages with the same name, and then upload HAR packages with the same name. (After the packages are removed, uploading third-party packages with the same name will be restricted and locked for a period of time to prevent abuse.) You can set the upload_lock_hour parameter in the config.yaml file to adjust the lock period.

#### An Error Is Reported When ohpm install XX.har Is Executed to Download Packages from ohpm-repo

#### After an Uplink Is Configured for ohpm-repo, the install Command Fails to Download the Package from the Repository Configured for the Uplink

- When an uplink is added, check whether the new uplink is selected in Repository manage. In the following figure, the new uplink is not selected and the Uplink field is empty.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/Lk0RyS6EQxO6RCenHVKRlA/en-us_image_0000002792863590.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=AD4362419D086F41569A3F9C62A427B0CDEEA8673778E99BDF4F30D9DD6780B8)
- If the required third-party package exists in the new uplink but cannot be downloaded, you may need to configure a proxy for the uplink. The configuration location is as follows:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7e/v3/mxBuawZsSMyCXNWQk3UIPQ/en-us_image_0000002792863600.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=66EEED540A208EAEFD5546F6D6C584593B8883B8A79464B6BD1EF6EF1C1CAAB2)

#### An Error Is Reported When the ohpm-repo Management Page Is Accessed

#### When the ohpm-repo Management Page Is Accessed, an Error Message indicating that the Request is Invalid Is Displayed

- Symptom: When a user accesses the ohpm-repo management page, an error message is displayed, indicating that the request is invalid.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f8/v3/YCkPLtDYTri_AJFvDCYJBQ/en-us_image_0000002821743483.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=1607DA54C7B30142DACB879FFA3AD7E6C52E0C7837B7E8D2C0B1C61C36961C39)

- Cause analysis: Since ohpm-repo 5.0.2, the anti-replay attack mechanism is added for interfaces. This mechanism verifies the timestamps in all data modification requests in ohpm-repo. If the difference between the timestamp carried in a request and the current time of the server exceeds 1 minute (earlier or later), the system rejects the request and returns an error indicating that the request is invalid.
- Solution: To ensure the normal running of the system, ensure that the time of the server is the same as that of the client.

#### Accessing the ohpm-repo Management Page Results in the "The encryption component is invalid" Error

- Symptom: When a user opens the ohpm-repo management page and accesses the uplink proxy configuration page under Repository manage or accesses the certificate authentication configuration page under Security manage, an error message "Invalid encryption component" is displayed, and the configured information is cleared.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ab/v3/BYU9WV7NQwmuNsSixac7sg/en-us_image_0000002792863606.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=98ECFE9F7153C30ECB90C12AE7465C36D89E31286D178A80B0B2FE50418D6698)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/bTWsow3CRJS2TzwhPx-aYQ/en-us_image_0000002821743517.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=6BCE3D40A3523ACB5C7863614D4C918A9EC5189AA08DCD4DA94E4834C4C2960E)
- Cause: The address information of the uplink proxy and the public key information for certificate authentication must be encrypted when stored, using the meta file located in the ohpm-repo deployment root directory (deploy_root) as the encryption component. If the meta file for encryption is different from that for decryption, data decryption fails.
- Solution:
  - If the problem is caused by version upgrade, obtain the meta file of the previous version and replace the meta file of the current version to ensure the consistency of the encryption component.
  - If decryption using the meta file fails due to other reasons, perform the following steps:
    1. Clear the content in the publickey and uplinkproxy tables in the database. (Back up the database before performing operations to prevent development from being affected by data deletion by mistake.)
    2. Delete the meta file of the failed decryption.
    3. Run the ohpm-repo install command again to generate a new meta file.
    4. On the ohpm-repo management page, reconfigure the uplink proxy information.
    5. On the ohpm-repo management page, reconfigure the public key data for certificate authentication.

#### Accessing the ohpm-repo Management Page Results in the "System configuration error. Contact your administrator." Error

- Symptom: When a user opens the ohpm-repo management page, an illegal request error is displayed, and the ohpm-repo runtime log reports an error: "verify reverse proxy usage: set "use_reverse_proxy" to false in config.yaml if not used, or refresh "x-forwarded-for" in Nginx if it is."
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3b/v3/k9iz0cjET3i7_HYf7559HQ/en-us_image_0000002821743491.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=FB1D8E40C4485C72D1120C6797E6BFF293C15820B11964B67F8B8E703C6817B7)
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f3/v3/zUnYUpHjTPqBzB6o3XuFkw/en-us_image_0000002792863574.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=DF892E228791ABABB3945F9F545ABD5D4D5B8007621D678CEAC9EA872A86DE89)

- Cause analysis: ohpm-repo 5.0.7 adds the use_reverse_proxy configuration item to the configuration file to determine whether a reverse proxy is used. If use_reverse_proxy is set to true but a reverse proxy is not used, or if the x-forwarded-for value is not updated when the reverse proxy is configured, the x-forwarded-for value obtained from the request header is empty, leading to the error.
- Solution: Ensure that use_reverse_proxy is set to true only if a reverse proxy is being used. In addition, be sure to update the x-forwarded-for value in your proxy configuration (this update is only necessary at the outermost proxy if there is a chain of proxies involved). The configuration command is proxy_set_header x-forwarded-for $remote_addr.

#### README in the Package Appears Blank During Access to the ohpm-repo Package Details Page via a Browser

- Symptom: When you access the package details page of an ohpm-repo private repository in a browser, the README file in the package appears blank, and the error "Uncaught TypeError: tokens.at is not a function" is reported in the console.

- Cause analysis: For marked versions 15.x and later, this third-party library uses Array.prototype.at() defined in ES2022. This method is unsupported by some earlier browser versions, triggering a parsing error and preventing content rendering.
- Solution: Upgrade the browser to the latest version or use another browser.

#### Configuring Environment Variables for the ohpm-repo Tool

#### Windows

1. In the search box on the taskbar or Start menu, search for environment variables and select Edit the system environment variables.
2. In the opened System Properties window, click the Environment Variables... button at the bottom right.

1. In the Environment Variables window, locate and select the Path variable under the system variables section, then click Edit....
2. In the Edit environment variable window, click New, then enter the full path to the bin directory under the directory where the ohpm-repo tool package is decompressed.
3. Click OK on all open windows to save the changes.
4. Reopen the CLI and run the ohpm-repo commands.

#### Linux and macOS

1. Open the CLI and run the following command to edit the .bashrc file:
  ```
  vim ~/.bashrc
  ```
2. Press i to enter the insert mode (-- INSERT -- is displayed at the bottom).
3. Navigate to the end of the file, create a new line, and add the following content:
  ```
  export PATH="$PATH:[Specified path]"  // Replace [Specified path] with the path of the bin directory under the directory where the ohpm-repo tool package is decompressed.
  ```
4. Press Esc to exit the insert mode, enter :wq, and press Enter to save the modifications and exit.
5. Run the following command to apply the configuration changes. The ohpm-repo commands are now ready for use.
  ```
  source ~/.bashrc
  ```
