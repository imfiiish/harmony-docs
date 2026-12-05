---
title: "Using the Emulator"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-commandline-emulator
fileName: ide-commandline-emulator
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Command Line Tools"
updated: "2026-12-03 06:50:20"
---
# Using the Emulator

Since version 6.1.0 Release, Command Line Tools integrates the Emulator, supporting Windows and macOS platforms for independent emulator operations such as emulator creation, startup, shutdown, and image download.

Since version 26.0.0, the Emulator is available on the Linux platform. For details, see [Using the Emulator on Linux](#section15887175165919).

To use Command Line Tools on macOS, if a dialog prompts that the Emulator cannot be verified by the developer check, you can go to **Settings** > **Privacy & Security** and select **Open Anyway** for the Emulator, or use the [Emulator under the DevEco Studio directory](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-command-line).

#### Environment Setup

The Emulator is located in the **emulator** directory under the **command-line-tools** installation directory. You can run commands in either of the following ways:

- Method 1: Go to the emulator directory via the CLI and run the command.
- Method 2: Configure environment variables and then run the command in any directory.
  - Setting environment variables on Windows:
    Add the path **{command-line-tools installation directory}*/emulator** to the system or user **PATH** variable. After the configuration is complete, open the CLI window again for the environment variable to take effect.
  - Setting environment variables on macOS or Linux:
    Open the CLI terminal and run the following command:
    ```
    export PATH={command-line-tools installation directory}/emulator:$PATH
    ```

#### Emulator Commands

For details about Emulator commands, see [Using the Emulator via the CLI](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-command-line).

#### Pushing Packages and Debugging on the Emulator

You can use the hdc tool to push packages and debug on the emulator.

1. Before use, verify the connection between the emulator and hdc. The IP address and port number of the emulator are 127.0.0.1:5555. If the port number is occupied, it increments by 2 starting from 5555, for example, 5555, 5557, and 5559, with the range between 5555 and 15555.
  ```
  hdc list targets
  ```
2. If the connection is not established, run the hdc tconn *{IP address:port number}* command to connect to the emulator. For example:
  ```
  hdc tconn 127.0.0.1:5555
  ```
3. After a successful connection, use hdc to install or uninstall apps on the emulator. For details, see About This Kit.

#### Using the Emulator on Linux

Since version 26.0.0, the Emulator can be used on the Linux platform.

#### Environment Setup

Currently, only Ubuntu 18.04 and later versions are supported. Before using the Emulator, install the required dependencies. For example, if you are using Ubuntu 18.04, run the following command:

```
apt install -y libatomic1 libpulse0 libegl1 libgbm1 libgl1 libpng16-16 libfontconfig1 libfreetype6 libxcb-icccm4 libxcb-image0 libxcb-keysyms1 libxcb-randr0 libxcb-render-util0 libxcb-shape0 libxcb-xinerama0 libxcb-xkb1 libsm6 libice6 libxkbcommon-x11-0 libxkbcommon0 libglib2.0-0
```

#### Constraints

- The emulator on Linux depends on the KVM capability of the system. You need to manually add the current user of the Emulator program to the group to which /dev/kvm belongs.
- The graphics rendering of the emulator on Linux depends on the device rendering nodes under /dev/dri, such as card0 and renderD128. You need to manually add the current user of the Emulator program to the user group of the related nodes.
- If you need to use a third-party remote desktop tool to operate Linux, ensure that the graphics driver available for the tool supports OpenGL 4.1 or later.

#### Emulator Command Differences

For the Linux environment without a GUI, the [command for starting the emulator](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-command-line#section1986131715236) must contain the **-noWindow** parameter. Other commands are the same as those for Windows and macOS. For details, see [Using the Emulator via the CLI](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-command-line).
