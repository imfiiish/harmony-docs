---
title: "Security Configuration"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration-guide
fileName: ide-ohpm-repo-configuration-guide
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool"
updated: "2026-12-03 06:51:48"
---
# Security Configuration

This section lists the recommended security configuration items designed to enhance the security and reliability of ohpm-repo. You can adopt these configurations as needed.

#### Principle of Least Privilege for Startup

To reduce risks and improve system stability and maintainability, ohpm-repo must be started and deployed with non-root permissions.

#### Encrypted Connection and Listening IP Address

By default, the value of

listen

is

http://localhost:8088

, indicating that the HTTP protocol is used and the listening IP address is

localhost

. To ensure secure data transmission, you are advised to set the

listening IP address

in the

listen

configuration to a specific machine IP address and use HTTPS as the communication protocol. Alternatively, you can use HTTPS

reverse proxy

for ohpm-repo. When using a

custom authentication plugin

or

custom storage plugin

, it is recommended that HTTPS be used as the communication protocol if network communication is involved.

```
listen: https://<IP address of the host where ohpm-repo is deployed>:8088
```

#### Multi-Instance Deployment

ohpm-repo stores third-party package data of private repositories. To prevent data loss and ensure high availability of ohpm-repo, you are advised to use [MySQL](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_li1552633682171146) for [metadata storage](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_db) and [custom storage plugins](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#li620610378133) for [package data storage](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_store), and [deploy multiple ohpm-repo instances](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-deploy-multiple-instances) through load balancing.

**MySQL storage**

- type: plugin name. Set this parameter to mysql.
- config: plugin configuration. The options are as follows:
  - host: address of the database host
  - port: database port
  - username: database username
  - password: database user password (Set this parameter to plaintext, which will be converted into ciphertext in the deployment directory.)
  - database: database name

Configurations for reference:

```
db:                         
  type: mysql
  config:
    host: "localhost"
    port: 3306
    username: "tctAdmin"
    password: "password"
    database: "repo"
```

**Custom storage**

Use custom plugins for storage. The specific configuration is as follows:

- type: type of the custom storage plugin. Set it to custom.
- config: plugin configuration. The options are as follows:
  - export_name: name of the plugin export class.
  - plugin_path: an absolute path of the plugin or a path relative to the ohpm-repo software package. You are advised to place the plugin in the plugins directory of the software package.
  - custom_field: user-defined field. You can obtain its value by using the getStorageConfigInfo method of libs/common/getStorageConfigInfo.js in the decompressed package of ohpm-repo.
  - server: address for downloading packages from the local repository
    - If the value of host in the listen configuration option is not 0.0.0.0, server uses the complete format of listen by default. For example, if the value of listen is 127.0.0.1:8088, the default value of server is https://127.0.0.1:8088.
    - If host in listen is set to 0.0.0.0, the value of host in server is localhost, for example, https://localhost:8088. You are advised to manually change the value of host to the IP address/domain name of the local host. For example, if the value of listen is 0.0.0.0:8088, set server to https://<*Local IP address/domain name*>:8088.
    - If the ohpm-repo service needs to be accessed through the reverse proxy, set this field to the domain name of the reverse proxy server. When ohpm-repo is deployed in multi-instance mode, be sure to configure a reverse proxy server, and set use_reverse_proxy to true.

Configurations for reference:

```
store:
  type: custom                                            
  config:
    export_name: "MyStorage"                              
    plugin_path: "plugins/storagePlugin/MyStorage"        
    custom_field: "test"                                  
    #server: https://localhost:8088
```

#### Anonymous Access Prohibition

By default, all package information in the ohpm-repo repository is accessible and downloadable by any user. To prevent unauthorized access, choose **System setting** > **System safety** on the ohpm-repo management page and disable the anonymous access feature (enabled by default). After the feature is disabled, only users [with read-only or read-write access tokens](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-certification#li168806431480) specified in the .ohpmrc file can access the packages you upload to ohpm-repo.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/19/v3/t1iKy1y8QeiIGqsMro9WqA/en-us_image_0000002821743439.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=495741238C68B4364C513DF64917540CE814BAA716E7B8D3801678F306F46DF6)

#### Access Rate Limiting

To prevent malicious users from excessively accessing the repository, set the [user_rate_limit](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_server) option, which enforces a default limit of 100 requests per second per user, with a configurable range of (0, 10000].

```
user_rate_limit: 100
```

#### Upload Frequency Control

To prevent malicious users from frequently releasing third-party packages, set the [upload_max_times](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_server) option, which limits the maximum number of uploads per user within a 24-hour period. By default, the value is 100. You can modify this value (to **1000**, for example) within the range (0, 100000] based on operational requirements.

```
upload_max_times: 1000
```
