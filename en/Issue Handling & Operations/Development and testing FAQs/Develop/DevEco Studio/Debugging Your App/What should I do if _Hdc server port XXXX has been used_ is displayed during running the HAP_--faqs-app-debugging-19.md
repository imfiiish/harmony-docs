---
title: "What should I do if 'Hdc server port XXXX has been used' is displayed during running the HAP?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-app-debugging-19
fileName: faqs-app-debugging-19
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > DevEco Studio > Debugging Your App"
updated: "2026-05-15 01:46:30"
---
# What should I do if "Hdc server port XXXX has been used" is displayed during running the HAP?

**Symptom**

When the HAP is running in the device, the error message "Hdc server port XXXX has been used. Configure environment variable 'OHOS_HDC_SERVER_PORT' and restart DevEco Studio." is displayed.

**Solution**

This issue occurs because the default HDC port (8710) is being used by another process, preventing the service from starting. To resolve this issue:

Method 1: Stop the application that occupies the port.

1. Run the command line tool and enter **netstat -ano | findstr *Port number** to query the process ID (PID) that occupies the port number.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/NgP_WSlNRfGabq0EPFgBHA/en-us_image_0000002229604025.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=3D94937FFBED14DA6B7493F941AB49E658B27D95278D49640EC89B4930B29771)
2. Open **Task Manager**, click the **Details** tab, and locate the application based on the PID.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/af/v3/lh4nVka6SAWx-fvZSe59jw/en-us_image_0000002229758501.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=E71005E4A43B3DF7F8860A1FDADD8588E0DCD987CABF2BB1B0074692867DC385)
3. Stop the application and restart DevEco Studio.

Method 2: Set other environment variables for the hdc port number.

- Setting environment variables in Windows:
  Choose **This PC** > **Properties** > **Advanced system settings** > **Advances** > **Environment Variables**, add the variable **OHOS_HDC_SERVER_PORT**, and set its value to any port number not in use, such as **7035**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5e/v3/K045wfJDT1yCh1jQIdJi3Q/en-us_image_0000002229604017.png?HW-CC-KV=V1&HW-CC-Date=20261205T130724Z&HW-CC-Expire=31536000000&HW-CC-Sign=23D697651FBA94955E55999C6299029B5A884C24A03D9413733A9140E362BDA4)
  Then restart DevEco Studio.
- Setting environment variables in macOS:
  1. Start the terminal and run the following command:
    ```
    echo $SHELL
    ```
    - If the command output is /bin/bash, open the .bash_profile file.
      ```
      vi ~/.bash_profile
      ```
    - If the command output is /bin/zsh, open the .zshrc file.
      ```
      vi ~/.zshrc
      ```
  2. Press i to enter Insert mode.
  3. Enter the following content to add OHOS_HDC_SERVER_PORT information to PATH.
    ```
    OHOS_HDC_SERVER_PORT=7035
    launchctl setenv OHOS_HDC_SERVER_PORT $OHOS_HDC_SERVER_PORT
    export OHOS_HDC_SERVER_PORT
    ```
  4. Press Esc to exit the edit mode, enter :wq, and press Enter to save the settings.
  5. Run the command for the environment variable to take effect.
    - If the .bash_profile file is opened in 1, run the following command:
      ```
      source ~/.bash_profile
      ```
    - If the .zshrc file is opened in 1, run the following command:
      ```
      source ~/.zshrc
      ```
  6. Then restart DevEco Studio.

Method 3: If the port is not occupied, check whether the port is blocked by the firewall. If it is, unblock the port and then restart DevEco Studio to try again.
