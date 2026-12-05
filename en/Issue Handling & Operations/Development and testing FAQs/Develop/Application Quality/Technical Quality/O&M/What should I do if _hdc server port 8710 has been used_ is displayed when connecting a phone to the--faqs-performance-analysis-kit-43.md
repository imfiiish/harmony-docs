---
title: "What should I do if 'hdc server port 8710 has been used' is displayed when connecting a phone to the computer?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-performance-analysis-kit-43
fileName: faqs-performance-analysis-kit-43
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Quality > Technical Quality > O&M"
updated: "2026-05-15 01:46:55"
---
# What should I do if "hdc server port 8710 has been used" is displayed when connecting a phone to the computer?

- Method 1: Stop the application that occupies the port.
  1. Run the command line tool and enter netstat -ano | findstr *Port number* to query the process ID (PID) that occupies the port number.
  2. Open Task Manager, click the Details tab, and locate the application based on the PID.
  3. Stop the application and restart DevEco Studio.
- Method 2: Set other environment variables for the hdc port number.
  1. Set environment variables in Windows:
    Choose **This PC** > **Properties** > **Advanced system settings** > **Advances** > **Environment Variables**, add the variable *OHOS_HDC_SERVER_PORT*, and set its value to any port number not in use.
  2. Set environment variables in macOS:
    a. Start the terminal tool and run the **echo $SHELL** command. Based on the command output, run the following commands:
    If the output is **/bin/bash**, run the **vi ~/.bash_profile** command to open the **.bash_profile** file.
    If the output is **/bin/zsh**, run the **vi ~/.zshrc** command to open the **.zshrc** file.
    b. Press **i** to enter **Insert** mode.
    c. In the following content to add **OHOS_HDC_SERVER_PORT** information to **PATH**.
    ```
    OHOS_HDC_SERVER_PORT= port number
    launchctl setenv OHOS_HDC_SERVER_PORT $OHOS_HDC_SERVER_PORT
    export OHOS_HDC_SERVER_PORT
    ```
    d. Press **Esc** to exit the edit mode, and then input **:wq** and press **Enter** to save the settings and exit.
    e. Run the following command for the environment variable to take effect.
    If the **.bash_profile** file is opened in step 1, run the **source ~/.bash_profile** command.
    If the **.zshrc** file is opened in step 1, run the **source ~/.zshrc** command.
    f. Restart DevEco Studio.
