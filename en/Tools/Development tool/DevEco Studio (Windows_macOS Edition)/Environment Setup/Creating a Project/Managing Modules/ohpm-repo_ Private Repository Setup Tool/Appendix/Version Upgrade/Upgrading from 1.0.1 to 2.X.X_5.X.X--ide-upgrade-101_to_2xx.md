---
title: "Upgrading from 1.0.1 to 2.X.X/5.X.X"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-upgrade-101_to_2xx
fileName: ide-upgrade-101_to_2xx
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool > Appendix > Version Upgrade"
updated: "2026-12-03 06:52:00"
---
# Upgrading from 1.0.1 to 2.X.X/5.X.X

This section describes the procedure for upgrading to 2.*X*.*X* as an example, which is the same as that for upgrading to 5.*X*.*X*.

Before the upgrade, back up the historical data in the ohpm-repo tool to prevent data loss caused by misoperations during upgrade. The following data needs to be backed up: data in the ohpm-repo deployment root directory [<deploy_root>](#li10435216234), metadata in **db**, and third-party package data in **store**. For details, see [Data Backup](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-data-backup).

1. Stop the ohpm-repo service of the earlier version: If the ohpm-repo service of the earlier version is still running, stop it before the upgrade. Go to the **bin** directory in the directory where the ohpm-repo tool package of version 1.0.1 is decompressed and run the **stop** command.
  ```
  ohpm-repo stop
  ```
  To use ohpm-repo in another directory, add the path to the **bin** folder in the directory where the ohpm-repo tool package of the target version is decompressed to the [system environment variable](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-faq#section1270373714319) **path**.

1. Download the ohpm-repo tool package of version 2.X.X and decompress it to an empty folder.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f2/v3/nyWzV2xDRBCJhgYqf9oByA/en-us_image_0000002792863548.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=1EE29EA97130039BA49F1389B423715C76AFA284B3EE20C4ADE638425D3A79CD)

1. After installation, go to the bin directory in the directory where the ohpm-repo tool package is decompressed and run the following command:
  ```
  ohpm-repo -v
  ```
  If the version number 2.*X*.*X* is displayed, the decompression is successful.

1. Extract the configuration file information from version 1.0.1 to the configuration file of version 2.X.X due to significant differences between their configuration files. For detailed operations, see the following information:
  - Skip this step if ohpm-repo 1.0.1 uses the default configuration file and default configuration options.
  - The configuration file of version 1.0.1 is saved at <*deploy_root*>/conf/config.yaml, and that of version 2.X.X is saved at <*ohpm-repo version 2.X.X decompression directory*>/conf/config.yaml.
  - <*deploy_root*>: root directory for deploying ohpm-repo
    1. Windows: ~/AppData/Roaming/Huawei/ohpm-repo
    2. Others: ~/ohpm-repo
  - [listen](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_listen): Copy the listen value of the earlier version to the configuration file of the new version. If the listen value of the earlier version was specified using the start command, you must manually enter it in the configuration file. For the new version, the listen value cannot be specified using commands.
  - [https](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_https): If the protocol configured for listen is HTTPS, copy the values of https.key and https.cert from the earlier version to https_key and https_cert in the new version.
    ```
    # Earlier version 1.0.1
    https:
      key: ./ssl/server.key     
      cert: ./ssl/server.crt
    
    # New version 2.X.X
    https_key: ./ssl/server.key       
    https_cert: ./ssl/server.crt
    ```
  - [server](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_server): The server of the earlier version has eight parameters. Copy their values to the numeric limit section module of the new version and replace the corresponding numbers with these values.
    - The api_timeout parameter is introduced since version 1.1.0
    - During version upgrade, the parameter information changes. For details, see the *<Decompression directory>*/conf/config.yaml file.
    ```
    # Earlier version 1.0.1
    server:
      max_package_size: 10
      max_extract_size: 50
      max_extract_file_num: 10240
      user_rate_limit: 100
      fetch_timeout: 60
      keep_alive_timeout: 60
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
  - [db](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_db): The earlier version supports only fileDB local storage, but not MySQL. Therefore, use the template whose db.type is filedb in the new version and copy the value of db.plugin_config.path in the earlier version to db.config.path in the new version.
    ```
    # Earlier version 1.0.1
    db:
      plugin_name: ohpm-repo-plugin-filedb
      plugin_config:
        path: ./db  
    
    # New version 2.X.X
    db:
      type: filedb
      config:
        path: ./db
    ```
  - [store](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_store): The earlier version supports only local storage, but not SFTP. Therefore, use the template whose store.type is fs in the new version, and copy the values of store.plugin_config.path and store.plugin_config.server in the earlier version to store.config.path and store.config.server in the new version.
    In ohpm-repo 2.0.0, the default value of **listen** has been changed to **0.0.0.0:8088**. If the value of **host** in **listen** is set to **0.0.0.0**, the **store.config.server** field is mandatory and must be set to a detailed address, for example, **http://localhost:8088**.
    ```
    # Earlier version 1.0.1
    store:
      plugin_name: ohpm-repo-plugin-fs
      plugin_config:
        path: ./storage
        #server: http://localhost:8088
    
    # New version 2.X.X
    store:
      type: fs
      config:
        path: ./storage
        #server: http://localhost:8088
    ```
  - [uplink](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-configuration#en-us_topic_0000001745376470_uplink): Copy the values of uplink.store_path and uplink.cache_time in the earlier version to uplink_store_path and uplink_cache_time in the new version.
    ```
    # Earlier version 1.0.1
    uplink:
      store_path: ./uplink
      cache_time: 168
      
    # New version 2.X.X
    uplink_store_path: ./uplink
    uplink_cache_time: 168
    ```
2. (Optional) If the new version uses the new deployment directory <*new_deploy_root*>, you must manually migrate data.
  - Perform Steps 1 to 4 to decompress and copy configuration information.
  - Check whether the specified new deployment directory <*new_deploy_root*> exists. If the directory does not exist, create it. The new deployment directory must exist and be empty.
  - Copy all files in the <deploy_root> directory of the earlier version to the <*new_deploy_root*> directory of the new version.
  - Open the root directory where the ohpm-repo package of the new version is decompressed, go to the conf directory, and modify the value of deploy_root in the config.yaml file to the new deployment directory <*new_deploy_root*>.
  When the new deployment directory is used, the meta file in the deployment directory of the earlier version must be migrated to the deployment directory of the new version. Otherwise, the data encrypted using the meta encryption component cannot be correctly decrypted.
3. Go to the bin directory in the directory where the ohpm-repo tool package is decompressed after copying and replacing the configuration file information, and run the following command to start the service of the new version:
  - Run the install command:
    ```
    ohpm-repo install
    ```
    The following is an output example:
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/b3a4l5umRKSY-WJvpOSYkA/en-us_image_0000002821743453.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=01475A4EDF490834F219C5E110759B38D4E9DD40908CBC1F391A8261510A9BCB)
  - After installation, reload environment variables as prompted. The reload methods vary with the operating system (Windows or Linux/macOS):
    - Windows: Close the current window and open a new window.
    - Linux or macOS: Run the *source ~/.bashrc* or **. ~/.bashrc** command on the CLI.
  - Run the start command.
    ```
    ohpm-repo start
    ```
    The following is an output example:
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/15/v3/cVEsqHjyToS47TKvlqxFJA/en-us_image_0000002821823459.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=593E0B498B749FF575AA027B487D35AA253D13FD329E798804D91709FA9E207F)
    If you have accessed the ohpm-repo page before the upgrade, refresh the page after the upgrade.
