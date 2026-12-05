---
title: "Upgrading from 1.1.0 to 2.X.X/5.X.X"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-upgrade-110_to_2xx
fileName: ide-upgrade-110_to_2xx
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool > Appendix > Version Upgrade"
updated: "2026-12-03 06:52:01"
---
# Upgrading from 1.1.0 to 2.X.X/5.X.X

This section describes the procedure for upgrading to 2.*X*.*X* as an example, which is the same as that for upgrading to 5.*X*.*X*.

Before the upgrade, back up the historical data in the ohpm-repo tool to prevent data loss caused by misoperations during upgrade. The following data needs to be backed up: data in the ohpm-repo deployment root directory [<deploy_root>](#li10435216234), metadata in **db**, and third-party package data in **store**. For details, see [Data Backup](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-data-backup).

1. Stop the ohpm-repo service of the earlier version. If the ohpm-repo service of the earlier version is still running, stop it before the upgrade. Go to the **bin** directory under the directory where the ohpm-repo tool package of version 1.1.0 is decompressed and run the **stop** command.
  ```
  ohpm-repo stop
  ```
  - If multiple instances are deployed, stop the ohpm-repo service on all hosts before the upgrade.
  - To use ohpm-repo in another directory, add the path to the bin folder in the directory where the ohpm-repo tool package of the target version is decompressed to the system environment variable path.

1. Download the ohpm-repo tool package of version 2.X.X and decompress it to an empty folder.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/44/v3/VFVv2f8NQHiHCNRpO1eC6A/en-us_image_0000002793023474.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=8248028D6B7784FF362CE442D6CC07402AD71BB6F6AB71E9B6A27F4EC7AF1E17)
2. After installation, go to the **bin** directory in the directory where the ohpm-repo tool package is decompressed and run the following command:
  ```
  ohpm-repo -v
  ```
  If the version number 2.*X*.*X* is displayed, the decompression is successful.
3. Extract the configuration file information from version 1.1.0 to the configuration file of version 2.*X*.*X* due to significant differences between their configuration files. For detailed operations, see the following information:
  - Skip this step if ohpm-repo 1.1.0 uses the default configuration file and default configuration options.
  - The configuration file of version 1.1.0 is saved at <*deploy_root*>/conf/config.yaml, and that of version 2.X.X is saved at <*ohpm-repo version 2.X.X decompression directory*>/conf/config.yaml.
  - <*deploy_root*> is the directory for deploying ohpm-repo. You can view the directory in the .deploy_root file in the directory where the ohpm-repo tool package of version 1.1.0 is decompressed.
  - [listen](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_listen): Copy the listen value of the earlier version to the configuration file of the new version. If the listen value of the earlier version was specified using the start command, you must manually enter it in the configuration file. For the new version, the listen value cannot be specified using commands.
  - [https](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_https): If the protocol configured for listen is HTTPS, copy the values of https.key and https.cert in the earlier version to https_key and https_cert in the new version.
    ```
    # Earlier version 1.1.0
    https:
      key: ./ssl/server.key     
      cert: ./ssl/server.crt
    # New version 2.X.X
    https_key: ./ssl/server.key       
    https_cert: ./ssl/server.crt
    ```
  - [deploy_root](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_deploy_root): Open the .deploy_root file in the directory where the ohpm-repo tool package of version 1.1.0 is decompressed and copy the path information in the file to the configuration item deploy_root in the configuration file of the new version.
    If the **deploy_root** directory for deploying ohpm-repo of version 1.1.0 uses the default path, skip this step.
    - <*deploy_root*>: directory for deploying ohpm-repo
      1. Default path for Windows: ~/AppData/Roaming/Huawei/ohpm-repo
      2. Default path for other systems: ~/ohpm-repo
  - [server](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_server): The server of the earlier version has nine parameters. Copy their values to the numeric limit section module of the new version and replace the corresponding values.
    - The api_timeout parameter is introduced since version 1.1.0
    - During version upgrade, the parameter information changes. For details, see the *<Decompression directory>*/conf/config.yaml file.
    ```
    # Earlier version 1.1.0
    server:
      max_package_size: 10
      max_extract_size: 50
      max_extract_file_num: 10240
      user_rate_limit: 100
      fetch_timeout: 60
      keep_alive_timeout: 60
      api_timeout: 60
      upload_lock_hour: 24
      upload_max_times: 100   
      
    # New version 2.X.X
    max_package_size: 10
    max_extract_size: 50
    max_extract_file_num: 10240
    user_rate_limit: 100
    fetch_timeout: 60
    keep_alive_timeout: 60
    api_timeout: 60
    upload_lock_hour: 24
    upload_max_times: 100
    ```
  - [db](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_db): If data is stored in a local disk, copy the value of db.plugin_config.path in the earlier version to db.config.path in the new version. If data is stored in MySQL, copy the values configured in db.plugin_config in the earlier version to db.config in the new version.
    ```
    # Earlier version 1.1.0: local storage
    db:
      plugin_name: ohpm-repo-plugin-filedb
      plugin_config:
        path: ./db  
    # New version 2.X.X: local storage
    db:
      type: filedb
      config:
        path: ./db
    ```
    ```
    # Earlier version 1.1.0: MySQL storage
    db:
      plugin_name: ohpm-repo-plugin-mysqlDB
      plugin_config:
        host: "localhost"
        port: 3306
        username: "root"
        password: "password"
        database: "repo"
    # New version 2.X.X: MySQL storage
    db:
      type: mysql
      config:
        host: "localhost"
        port: 3306
        username: "root"
        password: "password"
        database: "repo"
    ```
  - [store](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_store): If the file is stored in a local disk, copy the values of store.plugin_config.path and store.plugin_config.server in the earlier version to store.config.path and store.config.server in the new version. If the file is stored in SFTP, copy the values configured in store.plugin_config in the earlier version to store.config in the new version.
    In ohpm-repo 2.0.0, the default value of **listen** has been changed to **0.0.0.0:8088**. If the value of **host** in **listen** is set to **0.0.0.0**, the **store.config.server** field cannot be omitted and **must be** set to a detailed address, for example, **http://localhost:8088**.
    ```
    # Earlier version 1.1.0: local storage
    store:
      plugin_name: ohpm-repo-plugin-fs
      plugin_config:
        path: ./storage
        #server: http://localhost:8088
    # New version 2.X.X: local storage
    store:
      type: fs
      config:
        path: ./storage
        #server: http://localhost:8088
    ```
    ```
    # Earlier version 1.1.0: SFTP storage
    store:
      plugin_name: ohpm-repo-plugin-sftp
      plugin_config:
        location:
          -
            name: test_one_sftp
            host: "localhost"
            port: 22
            read_username: "read"
            read_password: "encrypted_password"
            write_username: "write"
            write_password: "encrypted_password"
            path: /source22
          -
            name: test_two_sftp
            host: "localhost"
            port: 24
            read_username: "read"
            read_password: "encrypted_password"
            write_username: "write"
            write_password: "encrypted_password"
            path: /source24
        #server: http://localhost:8088
    
    # New version 2.X.X: SFTP storage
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
  - [uplink](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_uplink): Copy the values of uplink.store_path and uplink.cache_time in the earlier version to uplink_store_path and uplink_cache_time in the new version.
    ```
    # Earlier version 1.1.0
    uplink:
    store_path: ./uplink
    cache_time: 168
    
    # New version 2.X.X
    uplink_store_path: ./uplink
    uplink_cache_time: 168
    ```
  - [logs](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_logs): Copy the value of logs_path in the earlier version to logs_path in the new version.
  - [loglevel](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_loglevel): Copy the values of loglevel.run, loglevel.operate, and loglevel.access in the earlier version to loglevel_run, loglevel_operate, and loglevel_access in the new version.
    ```
    # Earlier version 1.1.0
    loglevel:
      run: info
      operate: info
      access: info
    
    # New version 2.X.X
    loglevel_run: info
    loglevel_operate: info
    loglevel_access: info
    ```
  In the configuration file of the new version, parameters such as [deploy_root](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_deploy_root) and [logs_path](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_logs) are added. You can retain the default values of these parameters during the upgrade.
4. (Optional) If the new version uses the new deployment directory <*new_deploy_root*>, you must manually migrate data.
  - Perform Steps 1 to 4 to decompress the package and copy and replace the configuration file information.
  - Check whether the specified new deployment directory <*new_deploy_root*> exists. If the directory does not exist, create it. The new deployment directory must exist and be empty.
  - Copy all files in the <deploy_root> directory of the earlier version to the directory of the new version.
  - Open the root directory where the ohpm-repo package of the new version is decompressed, go to the conf directory, and modify the value of deploy_root in the config.yaml file to the new deployment directory <*new_deploy_root*>.
  When the new deployment directory is used, the meta file in the deployment directory of the earlier version must be migrated to the deployment directory of the new version. Otherwise, the data encrypted using the meta encryption component cannot be correctly decrypted.
5. Go to the **bin** directory in the directory where the ohpm-repo tool package is decompressed after copying and replacing the configuration file information, and run the following command to start the service of the new version:
  - Run the install command:
    ```
    ohpm-repo install
    ```
    The following is an output example:
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/96/v3/ZYxnmkPMTkG-6A6hCspINQ/en-us_image_0000002821823413.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=29FBC1654B0BA70695F75E9C5CC9272A94B6E463AFB761C46F21BB1527777690)
  - After installation, reload environment variables as prompted. The reload methods vary with the operating system (Windows or Linux/macOS):
    - Windows: Close the current window and open a new window.
    - Linux or macOS: Run the *source ~/.bashrc* or **. ~/.bashrc** command on the CLI.
  - Run the start command:
    ```
    ohpm-repo start
    ```
    The following is an output example:
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/55/v3/we7Z127FRpicPGJC6kEoZg/en-us_image_0000002793023470.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=A10CD85782C52F491C814315B86AA6493C00B8AD8685A56072E1A99EF234AE1C)
6. Perform quick upgrade for multi-instance deployment hosts.
  In multi-instance deployment, you can upgrade one host, and then copy the configuration file to other hosts for quick upgrade. The procedure is as follows.
  This method requires that all configuration options except the root directory **deploy_root** be the same on the hosts where multiple instances are deployed.
  - Perform Steps 1 to 5 on the first host to upgrade the version, and then copy the config.yaml configuration file in the conf directory under the decompression directory of the new version.
  - Add the copied configuration file of the new version to other hosts to be upgraded.
  - Stop the services of the earlier version on the hosts to be upgraded.
    Stop the services of the earlier version.
    ```
    ohpm-repo stop
    ```
    To use ohpm-repo in another directory, add the path to the **bin** folder in the directory where the ohpm-repo tool package of the target version is decompressed to the [system environment variable](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-faq#section1270373714319) **path**.
  - Download and decompress the ohpm-repo tool package of version 2.X.X.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d5/v3/5Gn7EQp0QlmN1ZE7_N3iUg/en-us_image_0000002821743413.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=D0BBDAA709CF2FE38E586CA61214060DA2A2062C5B8B1D55000A149C4CFBFA2E)
  - Go to the bin directory in the directory where the ohpm-repo tool package is decompressed and run the following command to check the version:
    ```
      ohpm-repo -v
    ```
    If the version number 2.*X*.*X* is displayed, the installation is successful.
  - Copy the configuration file of the new version and use it to replace the configuration file in the conf directory under the directory where the ohpm-repo tool package of 2.X.X is decompressed.
  - Retain the deployment directory of the old configuration file. Open the .deploy_root file in the directory where the ohpm-repo tool package of version 1.1.0 is decompressed, and copy the path information in the file to the deploy_root configuration option in the configuration file of the new version.
  - Go to the bin directory in the directory where the ohpm-repo tool package is decompressed and run the following command to start ohpm-repo services of the new version:
    1. Run the install command:
      ```
      ohpm-repo install
      ```
      The following is an output example:
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/f0yCBHbNQsmcMaqEOb39-w/en-us_image_0000002821743417.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=0A27EA0A31DC603A8F87FF3390F8DF9F7442FC4D1307CC9EBBEEB1148ADBE4F9)
    2. After installation, reload environment variables as prompted. The reload methods vary with the operating system (Windows or Linux/macOS):
      - Windows: Close the current window and open a new window.
      - Linux or macOS: Run the *source ~/.bashrc* or *. ~/.bashrc* command on the CLI.
    3. Run the start command.
      ```
      ohpm-repo start
      ```
      The following is an output example:
      ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/77/v3/nQ6owHy4ROyTF17ki-y7Aw/en-us_image_0000002793023480.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=436FFA2E6617C52563D8F5485985860BCA5713A51A6F0E873DFC4A8A30A86DD5)
      If you have accessed the ohpm-repo page before the upgrade, refresh the page after the upgrade.
