---
title: "Getting Started"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-quickstart
fileName: ide-ohpm-repo-quickstart
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool"
updated: "2026-12-03 06:51:44"
---
# Getting Started

You cannot install and start ohpm-repo as the **root** user on Linux or macOS. Install and run it as a non-root user.

#### How to Install

1. Ensure that Node.js is installed and that environment variables are properly configured. For details about how to install Node.js, visit the [Node.js website](https://nodejs.org/download/release/latest/).
  The following lists compatible versions of ohpm-repo and Node.js:
  1. For ohpm-repo 5.4.4 and later versions, Node.js 24.x is recommended.
  2. For ohpm-repo 5.4.4 and earlier versions, if the data storage type is MySQL and the file storage type is SFTP, the supported Node.js version range is [18.x, 22.x].
2. Download the ohpm-repo tool package from the [Download Center](https://developer.huawei.com/consumer/en/download/ohpm-repo), and verify its integrity by following the instructions in **Tool Integrity**.
3. Decompress the ohpm-repo tool package.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/tIGJjWFcTdiicIvYGnruaA/en-us_image_0000002821823405.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=2B1F64C02D36A441263421370BB0DB6282B1329E0FE660076B0077D467028476)
4. Set the path of the **bin** directory in the directory where the ohpm-repo tool package is decompressed to the [system environment variable](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-faq#section1270373714319) **path**, and run the following command to query the version number:
  ```
  ohpm-repo -v
  ```
  If the version number (for example, 2.0.0) is displayed, the installation package is decompressed properly. If an error is reported, rectify the fault by referring to
  FAQs
  .
  For Linux and macOS, you are advised to use Bash or Zsh. If other shell types are used, the environment variables of the ohpm-repo deployment root directory [deploy_root](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_deploy_root) are written to the .bashrc file by default.
5. Before starting ohpm-repo, go to the **conf** directory where the ohpm-repo tool package is decompressed and open the **config.yaml** [configuration file](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration).
  **Methods of modifying the configuration file after ohpm-repo is started successfully:**
  - A configuration file is specified when you run the install command before starting ohpm-repo for the first time: Find the specified configuration file, modify the file content, run the install command again to specify the modified configuration file, and then run the start command to start ohpm-repo.
  - No configuration file is specified when you run the install command before starting ohpm-repo for the first time: By default, use the configuration file in the conf directory in the path where the ohpm-repo package is decompressed. Modify the file content and run the install and start commands again.
6. Check the **[listen](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_listen)** configuration. The default value is **localhost:8088**, indicating that only the local IP address can be listened on. If you want other hosts to access the system using the IP address or domain name, you are advised to change the value of **listen** to the IP address of the host where ohpm-repo is deployed.
  ```
  listen: <IP address of the host where ohpm-repo is deployed>:8088
  ```
7. Check the [deploy_root](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_deploy_root) configuration. If it is not configured, the default address is used. The path cannot be set to the root directory where ohpm-repo is decompressed.
8. Check the [db](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_db) and [store](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_store) configurations. db is the configuration option of metadata storage, and store is the configuration option of file storage. db supports FileDB local storage and MySQL database storage. store supports file storage, SFTP storage, and custom storage. db and store cannot be used together randomly and must comply with the mapping in Table 1. By default, db is set to the FileDB local storage, and store is set to the file storage.
  | db: Metadata Storage | Corresponding store Type |
  | --- | --- |
  | FileDB | file storage |
  | MySQL | File storage, SFTP storage, custom storage |
9. Check whether **[store.config.server](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_store)** is configured to specify the download address of the ohpm-repo repository. If this parameter is not set, the default value is used. For details, see [server: address for downloading the repository content](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_li922300957171146). You must set this parameter if the value of **host** in **[listen](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_listen)** is **0.0.0.0** and the local host has multiple network interfaces. In such cases, you are advised to change the value of **host** to the specific IP address/domain name of the local host. For example, if the value of **listen** is **0.0.0.0:8088**, set **server** to **http://<*IP address/domain name of the deployment host*>:8088**.
  - Use the IP address of the reverse proxy server if it is configured for the ohpm-repo service.
  - If ohpm-repo is started in multi-instance mode, a reverse proxy server must be configured. A unified download address is required for multiple instances.
  - For details about the configurations in the config.yaml file, see Configuration File.
10. Go to the **bin** directory where the ohpm-repo tool package is decompressed and run the **install** command:
  ```
  ohpm-repo install
  ```
  The following is an output example:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/69/v3/AjcujRDHRR67no7PyyfdNw/en-us_image_0000002821743409.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=702AA5FDDF4014D3DA81A397C34AAB00E74AADB5410BCE220C8631C59416ED5C)
11. After the installation is successful, you must update the environment variables for the deployment directory as prompted. The update method varies with the operating system — Windows or Linux/macOS.
  - Windows: Close the current window and open a new window.
  - Linux or macOS: Run the reload command in the CLI. If the shell is Bash, run the *source ~/.bashrc* or *. ~/.bashrc* command. If the shell is Zsh, run the *source ~/.zshrc* or *. ~/.zshrc* command.

#### How to Start

After installation, go to the **bin** directory in the directory where the ohpm-repo tool package is decompressed and run the following command to start ohpm-repo:

```
ohpm-repo start
```

If the startup is successful, the following log information is displayed:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/24/v3/4AJSqXydQgGH2OluZHoDEA/en-us_image_0000002821743389.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A7FD16770B72919ED9BC08CE36A967260A15E7E01FCC5F632044542C9913FF3)

When ohpm-repo is started for the first time, an administrator account is created by default. The account name is *admin* and the password is *12345Qq!*. You need to change the password upon first login, and then log in to the system again.

#### Obtaining Third-Party Libraries from ohpm-repo

You can configure the private repository for all projects. For example, run the following command:

```
ohpm config set registry <Configured ohpm-repo service address>/repos/ohpm
ohpm install
```

Alternatively, configure the **--registry** parameter on the CLI. For example, run the following command:

```
ohpm install @ohos/lottie --registry <Configured ohpm-repo service address>/repos/ohpm
```

<*Configured ohpm-repo service address*> indicates the value of **[store.config.server](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_store)** in the configuration file. For example, if **[store.config.server](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_store)** is set to **http://127.0.0.1:8088**, then the value of **registry** is **http://127.0.0.1:8088/repos/ohpm**. If **[store.config.server](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_store)** is not set, the default value is used.

#### Publishing Third-Party Libraries to ohpm-repo

The third-party libraries contain static shared packages (HARs) and dynamic shared packages (HSPs), which can be published using the ohpm CLI tool or web page.

Since the ohpm CLI tool 1.3.0 and ohpm-repo 1.1.0, HSPs can be published to ohpm-repo as .tgz files. In earlier versions, only HARs in .har files can be published.

#### Publishing with the CLI Tool

1. Run the following command to use the ssh-keygen tool to generate a public key and a private key:
  ```
  ssh-keygen -m PEM -t RSA -b 4096 -f <your_key_path>
  ```
  - <*your_key_path*>: name and storage path of the public key and private key. If only the name is contained, the current working path of the CLI is used as the storage directory.
  - As ohpm supports only key-based authentication, be sure to enter the password when generating the public and private keys.
  Example:
  ```
  ssh-keygen -m PEM -t RSA -b 4096 -f D:\path\my_key_path
  ```
  The public key and private key are stored in the **path** directory of drive D, named **my_key_path.pub** and **my_key_path**, respectively.

1. Log in to the ohpm-repo management page, click PersonalCenter in the upper-right corner of the home page and choose Security manage, add a public key, and paste the content of the public key file (<*your_key_path*>.pub) to the public key text box.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f0/v3/nDTaxC_8RjWSEOPWlydSow/en-us_image_0000002821743397.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=F4E86AD7E2C143C822433AC5941F6415C55D2D63C23E656171A20C2204FDCD9F)

1. Open the CLI tool and run the following command to set the private key path:
  ```
  ohpm config set key_path <your_key_path>
  ```

1. Log in to the ohpm-repo management page, click PersonalCenter in the upper-right corner of the home page, and copy the publish ID.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ae/v3/uvDbRfy3TzueK2mEu_PLQw/en-us_image_0000002793023446.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=A2913C1378CD8908E20FC2340A71AF6DA8CE2FFAE50DB7B66B7A4DE0FA4D90D5)

1. Run the following command to configure the publish ID in the .ohpmrc file:
  ```
  ohpm config set publish_id <your_publish_id>
  ```

1. Publish static shared packages (HARs) and dynamic shared packages (HSPs) of third-party libraries in different ways.
  - Static shared packages (HAR packages)
    Run the **ohpm publish <*HAR package path*>** command to publish HAR packages, where **<*HAR package path*>** must be a specified path pointing to a file with .har extension. Example:
    ```
    ohpm config set publish_registry <ohpm-repo management address>/repos/ohpm
    ohpm publish demo.har
    ```
    You can also run the following command with **--publish_registry** configured:
    ```
    ohpm publish demo.har --publish_registry <ohpm-repo management address>/repos/ohpm
    ```
  - Dynamic shared packages (HSPs)
    The dynamic shared packages (HSPs) cannot be directly published in ohpm-repo. You must first convert them to .tgz packages. For details, see [Building an HSP Module](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hsp#section1833373964217). The publishing process of .tgz packages is the same as that of HAR packages.
    To publish a .tgz package, run the **ohpm publish <*.tgz package path*>** command, where **<*.tgz package path*>** is the path to a file with .tgz extension. Example:
    ```
    ohpm config set publish_registry <ohpm-repo management address>/repos/ohpm
    ohpm publish demo.tgz
    ```
    You can also run the following command with **--publish_registry** configured:
    ```
    ohpm publish demo.tgz --publish_registry <ohpm-repo management address>/repos/ohpm
    ```
  - Check Developing and Referencing Shared Packages to find more information about how to develop HAR and HSP packages, how to convert HSPs to .tgz packages, and how to convert .tgz to .har.
  - The rules for the ohpm-repo management address are as follows:
    - If host in listen is not 0.0.0.0, use the full value of [listen](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_listen) as the ohpm-repo management address. For example, if listen is *localhost*:8088, set the management address to http://*localhost*:8088.
    - If host in listen is 0.0.0.0, replace it with the IP address/domain name of the server where ohpm-repo is deployed. For example, if listen is 0.0.0.0:8088, set the ohpm-repo management address to http://<*IP address/domain name of the server where ohpm-repo is deployed*>:8088.

#### Publishing on Web Pages

On the web page, log in to the ohpm-repo management page as an administrator. Go to **PersonalCenter** > **Repository manage**, and choose **Manage Third-Party Packages** > **Upload package** to upload a third-party package. The package name extension must be .har or .tgz.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a5/v3/EHsPpGseRTGrHA8ZmDi5fw/en-us_image_0000002793023450.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=28459DBB30DAA7709AC506028D43AA2798D5EC7417043796FB83DB0AFEFCE1C0)

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/97/v3/atIvUvN9SdSV43xBIj50ew/en-us_image_0000002821823417.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=2E009608F57767C9B4C1779DF72AD5C13F3F3A908A6F134B62269DEDE77E740A)
