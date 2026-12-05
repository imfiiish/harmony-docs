---
title: "Customizing the .hvigor Directory Path"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-hvigor-path
fileName: ide-hvigor-path
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Building an App > Configuring Your Build"
updated: "2026-12-03 06:51:12"
---
# Customizing the .hvigor Directory Path

By default, the **.hvigor** directory is located in the user directory, with specific paths depending on the operating system:

- Windows: C:\Users\username\.hvigor
- macOS: /Users/username/.hvigor
- Linux:
  - root user: /root/.hvigor
  - Non-root user: /home/username/.hvigor

If the disk space of the default directory is insufficient, customize the path of the **.hvigor** directory by using the following methods.

The custom **.hvigor** directory cannot contain spaces.

- Setting environment variables on Windows:
  Add the absolute path to the .hvigor directory under system or user variables.
  Variable name: **HVIGOR_USER_HOME**
  Variable value: absolute path where you want to store the **.hvigor** directory, for example, **D:\HvigorUserHome**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/52/v3/7mVdeVWiTc2leKO7ln-08g/en-us_image_0000002821822709.png?HW-CC-KV=V1&HW-CC-Date=20261205T130406Z&HW-CC-Expire=31536000000&HW-CC-Sign=DDBB32FBFC20F6CC5F0D0745B39F89872978E1BC36B3DF57D1ED9454C53B029F)
- Setting environment variables on macOS:
  To set environment variables for DevEco Studio on macOS, you can use
  launchd
  .
  - Temporary setting method:
    Execute the
    launchctl setenv
    command in the terminal and restart DevEco Studio to apply the changes.
    ```
    launchctl setenv HVIGOR_USER_HOME /Users/xx #Replace with the absolute path for the .hvigor directory
    ```
    Note that this setting will be lost after restarting your computer.
  - Permanent setting method:
    The method to set system variables on macOS can vary depending on the system version. The following is just one example. Adjust according to your specific system version.
    Add the following line to **/etc/launchd.conf** (if the file does not exist, you can create it yourself).
    ```
    setenv HVIGOR_USER_HOME /Users/xx #Replace with the absolute path for the .hvigor directory
    ```
    After making this change, restart your computer for the setting to take effect.
- Setting environment variables on Linux:
  Start the terminal tool and run the following command:
  ```
  vim ~/.bashrc
  ```
  Add the
  HVIGOR_USER_HOME
  environment variable:
  ```
  export HVIGOR_USER_HOME=/home/xx  #Replace with the absolute path for the .hvigor directory
  ```
  Save and close the file, then reload the .bashrc configuration file with the **source** command:
  ```
  source ~/.bashrc
  ```
