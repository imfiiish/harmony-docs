---
title: "Multi-Instance Deployment"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-deploy-multiple-instances
fileName: ide-ohpm-deploy-multiple-instances
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool > Deployment Guide"
updated: "2026-12-03 06:51:51"
---
# Multi-Instance Deployment

- You cannot install and start ohpm-repo as the root user on Linux or macOS. Install and run it as a non-root user.
- The multi-instance deployment mode is supported only when the db storage is MySQL and the store storage is SFTP or custom. In this section of multi-instance deployment, the db storage is MySQL and the store storage is SFTP.

#### Environment Setup

1. Prepare the MySQL database service.
2. Prepare at least one SFTP storage service. ohpm-repo can connect to a maximum of three SFTP services.
3. Ensure that Node.js is installed and that environment variables are properly configured. For details about how to install Node.js, visit the Node.js website.

- Ensure that the SFTP service port can be accessed by external devices.
- Specify the same storage root directory for the read and write users of the SFTP service.
- The following lists compatible versions of ohpm-repo and Node.js:
  1. For ohpm-repo 5.4.4 and later versions, Node.js 24.x is recommended.
  2. For ohpm-repo 5.4.4 and earlier versions, if the data storage type is MySQL and the file storage type is SFTP, the supported Node.js versions are within [18.x, 22.x].

#### Installing the ohpm-repo Tool

1. Decompress the ohpm-repo tool package.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/08/v3/dI4exhKxSvm_HcrR7cDl6g/en-us_image_0000002821743521.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=9158212149D170EE512290A5205939C08398CBACA4BA060A7C201D1971A1C386)
2. Set the path of the bin directory in the directory where the ohpm-repo tool package is decompressed to the system environment variable path, and run the following command to query the version number:
  ```
  ohpm-repo -v
  ```
  If the version number (for example, 2.0.0) is displayed, the installation package is decompressed properly. If an error is reported, rectify the fault by referring to [When the ohpm-repo install or ohpm-repo start Command Is Executed, the Error Message "server install failed: YAMLException: bad indentation of a mapping entry" Is Displayed](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-faq#section14413125433915).
  For Linux and macOS, you are advised to use Bash.
3. Go to the conf directory in the ohpm-repo decompression directory and modify the config.yaml configuration file.
  - Check the [listen](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_listen) configuration. The default value is localhost:8088, indicating that only the local IP address can be listened on. If you want other hosts to access the system using the IP address or domain name, you are advised to change the value of listen to the IP address of the host where ohpm-repo is deployed.
    ```
    listen: <IP address of the host where ohpm-repo is deployed>:8088
    ```
  - Check the [deploy_root](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_deploy_root) configuration. If it is not configured, the default address is used. Do not set this path to the root directory where ohpm-repo is decompressed.
  - MySQL is used for the data storage module
    db
    .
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
  - SFTP is used for the file storage module
    store
    . A maximum of three SFTP configurations can be set.
    ```
    store:                               
      type: sftp                         
      config:
        location:
          -      
            name: test_one_sftp          
            host: "localhost"           
            port: 22                     
            read_username: "read"   
            read_password: "password" 
            write_username: "write"   
            write_password: "password" 
            path: /source22 
          -  
            name: test_two_sftp
            host: "localhost"
            port: 24
            read_username: "read"
            read_password: "password"
            write_username: "write"
            write_password: "password"
            path: /source24
        #server: http://localhost:8088
    ```
    1. The storage path of the ohpm-repo file is **<*Storage root directory configured for the SFTP server*> +<*[Path](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_li1275312401171146) configured in the store*>**. The value of **path** must be a relative path and must start with a slash (/). For example, if the storage root directory of the SFTP server is **/user/sftp/data** and the [path](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_li1275312401171146) configured in **store** is **/source**, the final storage path of the ohpm-repo file is **/user/sftp/data/source**.
    2. When ohpm-repo is deployed in multi-instance mode, a reverse proxy server must be configured to forward client requests to multiple ohpm-repo instance servers. Therefore, **[store.config.server](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_store)** must be manually set to the domain name or IP address of the reverse proxy server and **[use_reverse_proxy](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#section1074004784011)** must be set to **true**.

1. Go to the bin directory where the ohpm-repo tool package is decompressed and run the install command:
  ```
  ohpm-repo install
  ```
  If the **--config** parameter is not configured, the **config.yaml** configuration file in the **conf** directory under the ohpm-repo decompression directory is used by default.
  If the installation is successful, the following information is displayed in the log:
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/vbMLSVF9QEKfvdR6uYwlJw/en-us_image_0000002821743513.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=F7ACE60E3BEB3367D16AFE00411C72AADE7012F2F8F91D293D24EA8930A06D3A)
2. After the installation is successful, you must reload environment variables as prompted. The reload method varies with the operating system — Windows or Linux/macOS.
  - Windows: Close the current window and open a new window.
  - Linux or macOS: Run the reload command in the CLI. If the shell is Bash, run the *source ~/.bashrc* or *. ~/.bashrc* command. If the shell is Zsh, run the *source ~/.zshrc* or *. ~/.zshrc* command.

#### Deploying the First Node

Go to the **bin** directory where the ohpm-repo tool package is decompressed and run the following command to start ohpm-repo:

```
ohpm-repo start
```

If the startup is successful, the following information is displayed in the log:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/41/v3/3lKj3G0aRAaXYrxnxCz1jw/en-us_image_0000002821743519.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=A66B65A9000E643571F508BFAB771F9188E79F8E60FD80C6E2AD3912A3B93ED1)

#### Packaging and Deployment

Packaging and deployment commands are provided to help you deploy multiple instances more easily.

#### Packaging

Run the **ohpm-repo pack <*deploy_root*>** command on the host where the multi-instance configuration is implemented and the ohpm-repo service instance is started for the first time.

```
ohpm-repo pack D:\ohpm-repo
```

This command is used to package and back up the **<*deploy_root*>/conf** and **<*deploy_root*>/meta** directories of ohpm-repo and generate compressed packages in the CLI working directory.

If the packaging is successful, the following information is displayed in the log:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/43/v3/KzVzhQUaQPOSOttCdq6Lfg/en-us_image_0000002793023580.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=63BE42C941D5C7B8C0264DF41F9095F3C2B378E553A42B9AFFC29144E12A59E2)

#### Deployment

Copy the package of the **pack** command to another computer. After decompression of the ohpm-repo tool package, run the **ohpm-repo deploy <*file_path*>** command to deploy a new instance.

```
ohpm-repo deploy D:\ohpm-repo\bin\pack_1695805599689.zip --deploy_root D:\new-ohpm-repo\ohpm-repo-deploy
```

- *<file_path>*: specifies the path of the backup package.
- --deploy_root: specifies the deployment root directory, which is used to store files generated when ohpm-repo is started. The default value is <*home directory of the existing user*>/ohpm-repo.

If the deployment is successful, the following information is displayed in the log:

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/16/v3/mTbioZd_QA2gGAkrvryusw/en-us_image_0000002792863610.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=4A60865826D2E2E3F2F9E830D73393E85B31B454739E4D4839F27C9C89DD5DBA)

After the deployment is successful, run the **ohpm-repo start** command to start ohpm-repo.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/U71FDkLyRtmV9W6VXpKS5g/en-us_image_0000002793023574.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=0E89A628C617A61B8DE929D063B23A5DC27B8A1DD2286BA91F2DBBEC8CC71854)

#### (Optional) Configuring Automatic Restart

Configure the automatic restart function for the ohpm-repo instance.

Before the configuration, add the **bin** directory of the ohpm-repo tool to the [system environment variable](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-faq#section1270373714319) **path**.

#### Linux

1. Create the startup script run-repo.sh in the bin directory of the ohpm-repo tool.
  ```
  touch run-repo.sh
  ```
2. Add the following content to the file, save the file, and close it:
  If the MySQL or SFTP service and ohpm-repo are deployed on the same server, place the commands for starting MySQL and SFTP before the **ohpm-repo start** command.
  ```
  #!/bin/bash
  ohpm-repo start
  ```
3. Set the script as an executable file.
  ```
  chmod +x run-repo.sh
  ```
4. Use the Linux scheduled task tool crontab to restart the automatic execution script. Edit the crontab configuration of the current user.
  ```
  crontab -e
  ```
5. Write the following content to the crontab configuration of the current user, save the file, and close it:
  ```
  @reboot /bin/sh run-repo.sh >/dev/null 2>&1
  ```

**run-repo.sh** indicates the path of the script to be executed. **>/dev/null 2>&1** indicates that the output is redirected to an empty device, that is, no information is output.

After the configuration, each time the system is started, the commands in the **run-repo.sh** script are automatically executed.

#### Windows

1. Create the run-repo.bat file and add the following content to the file:
  If the MySQL or SFTP service and ohpm-repo are deployed on the same server, place the commands for starting MySQL and SFTP before the **ohpm-repo start** command.
  ```
  @echo off
  call ohpm-repo start
  exit
  ```
2. Press Win+R, type shell:startup, and press Enter. The startup file dialog box is displayed. Cut the run-repo.bat file and paste it to the startup folder.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/bf/v3/hC8yjHWqTYi0k0zo2PwHQg/en-us_image_0000002793023578.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=28CEC9BF9A21F493E300244314777DB9B257DE4AA35679028DB0FE583831B3A9)

After the configuration, each time the system is started, the commands in the **run-repo.bat** script are automatically executed.
