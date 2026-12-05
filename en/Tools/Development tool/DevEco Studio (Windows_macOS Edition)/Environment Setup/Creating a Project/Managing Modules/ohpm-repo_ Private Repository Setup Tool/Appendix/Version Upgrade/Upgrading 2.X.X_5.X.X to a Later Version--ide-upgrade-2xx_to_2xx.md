---
title: "Upgrading 2.X.X/5.X.X to a Later Version"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-upgrade-2xx_to_2xx
fileName: ide-upgrade-2xx_to_2xx
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool > Appendix > Version Upgrade"
updated: "2026-12-03 06:52:02"
---
# Upgrading 2.X.X/5.X.X to a Later Version

This section describes the procedure for upgrading ohpm-repo 2.*X*.*X* or ohpm-repo 5.*X*.*X* to a later version.

1. Before the upgrade, back up the historical data in the ohpm-repo tool to prevent data loss caused by misoperations during upgrade. The following data needs to be backed up: data in the ohpm-repo deployment root directory [<deploy_root>](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-upgrade-110_to_2xx#li10435216234), metadata in **db**, and third-party package data in **store**. For details, see [Data Backup](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-data-backup).

2. If you want to change the storage mode of the metadata in **db** and third-party packages in **store**, see [Data Migration](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-repo-data-migration) after the upgrade.

1. Stop the ohpm-repo service of the earlier version. If the ohpm-repo service of the earlier version is still running, stop it before the upgrade.
  ```
  ohpm-repo stop
  ```
  - If multiple instances are deployed, stop the ohpm-repo service on all hosts before the upgrade.
  - To use ohpm-repo in another directory, add the path to the bin folder in the directory where the ohpm-repo tool package of the target version is decompressed to the system environment variable path.
2. Download the ohpm-repo tool package of the new version and decompress it to an empty folder.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/io1uIm1sR6yKoLDuZw2VMg/en-us_image_0000002821823571.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=8B63841A61C6A1EE9AC849F7417965FA809C778B44CF28A4302943CF08D55D90)
3. After installation, go to the **bin** directory in the directory where the ohpm-repo tool package is decompressed and run the following command:
  ```
  ohpm-repo -v
  ```
  If the new version number is displayed, the decompression is successful.
4. Copy the configuration file of the earlier version to the new version if both versions are 2.*X*.*X* or 5.*X*.*X*.
  - Find the configuration file of ohpm-repo of the earlier version. If no configuration file is specified in the earlier version, use the default configuration file: *decompression root directory of ohpm-repo of the earlier version*/conf/config.yaml.
  - Copy the configuration file of the earlier version to the conf folder in the ohpm-repo decompression directory of the new version to overwrite the default configuration file of the new version.
5. (Optional) If the new version uses the new deployment directory **<*new_deploy_root*>**, you must manually migrate data.
  - Perform Steps 1 to 4 to decompress the ohpm-repo package and copy and replace the configuration information.
  - Check whether the specified new deployment directory <*new_deploy_root*> exists. If the directory does not exist, create it. The new deployment directory must exist and be empty.
  - Copy all files in the <deploy_root> directory of the earlier version to the directory of the new version.
  - Open the root directory where the ohpm-repo package of the new version is decompressed, go to the conf directory, and modify the value of deploy_root in the config.yaml file to the new deployment directory <*new_deploy_root*>.
  When the new deployment directory is used, the meta file in the deployment directory of the earlier version must be migrated to the deployment directory of the new version. Otherwise, the data encrypted using the meta encryption component cannot be correctly decrypted.

1. Go to the **bin** directory in the directory where the ohpm-repo tool package is decompressed after copying and replacing the configuration file information, and run the following command to start the service of the new version:
  - Run the install command:
    ```
    ohpm-repo install
    ```
    The following is an output example:
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ef/v3/iEtphVL7RBa1HpT33RTGrw/en-us_image_0000002792863662.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=5427BC1B22A7485ABB5134044F8A2FFB6427864132633F293CA7578A6BBCC63A)
  - After installation, reload environment variables as prompted. The reload methods vary with the operating system (Windows or Linux/macOS):
    - Windows: Close the current window and open a new window.
    - Linux/macOS:
      - For versions earlier than 5.0.1, run the **source ~/.bashrc** or **.~/.bashrc** command on the CLI.
      - For 5.0.1 and later versions:
        Run the reload command on the CLI. If the shell is Bash, run the *source ~/.bashrc* or *. ~/.bashrc* command. If the shell is Zsh, run the *source ~/.zshrc* or *.~/.zshrc* command.
  - Run the start command:
    ```
    ohpm-repo start
    ```
    The following is an output example:
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b4/v3/woTgJFBsQ8WxRLmWrB5Ewg/en-us_image_0000002793023624.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=98B07B978134301789D9AFD04C1CB74CE56692FDB502B334651B882B2744BC8A)
    If you have accessed the ohpm-repo page before the upgrade, refresh the page after the upgrade.
2. Quick upgrade for multi-instance deployment hosts: In multi-instance deployment, perform Steps 1 to 6 to quickly upgrade other hosts.
