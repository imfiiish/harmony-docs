---
title: "UI-free Driver Development"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/driverextensionability
fileName: driverextensionability
lang: en
section: "Guides and API references > Guides > System > Hardware > Driver Development Kit > Extended Peripheral Driver Development"
updated: "2026-12-02 11:53:00"
---
# UI-free Driver Development

#### When to Use

Basic drivers without a UI are suitable for simple devices that do not require UI-based driver configuration, such as mice and keyboards, where only plug-and-play functionality is needed. You can use **DriverExtensionAbility** to develop such apps.

#### Basic Concepts

- DriverExtensionAbility
  [DriverExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-driverextensionability) is a Driver-type **ExtensionAbility** component that provides driver-related extension framework capabilities. For certain devices, external hardware modules can be plugged in to extend device capabilities, and the driver for the hardware module can be installed as an app. [DriverExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-driverextensionability) can be bound by an app through the APIs provided by [@ohos.driver.deviceManager (Peripheral Management)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-driver-devicemanager), and it processes related transactions in the background based on the app's requests.
  Each type of **ExtensionAbility** has its own context. The **DriverExtensionAbility** provides related capabilities through the [DriverExtensionContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-driverextensioncontext).

#### Environment Setup

Before you get started, make necessary preparations by following instructions in [Environment Preparation](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/environmental-preparation).

#### How to Develop

To implement a driver, create a DriverExtensionAbility in the DevEco Studio project. The procedure is as follows:

1. Create an HarmonyOS project. For details, see [Creating a Project](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-create-new-project). (If a project has been created in [UI-based Driver Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/externaldevice-guidelines), skip this step.)
2. In the **ets** directory of the project, right-click **New** > **Directory** to create a directory named **driverextability**.
3. In the **driverextability** directory, right-click and choose **New** > **ArkTS File** to create a file named **DriverExtAbility.ets**.
4. Import the related kit, and define the request code.
  ```
  import { DriverExtensionAbility } from '@kit.DriverDevelopmentKit';
  import { Want } from '@kit.AbilityKit';
  import { rpc } from '@kit.IPCKit';
  
  const REQUEST_CODE = 99; // Negotiate the request code with the peripheral client.
  ```
5. Open the **DriverExtAbility.ets** file, import [@ohos.rpc (RPC)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-rpc), override the **onRemoteMessageRequest()** method, receive the message sent by the application, and return the processing result to the application. **REQUEST_CODE** is used to verify the service request code sent by the application.
  ```
  class StubTest extends rpc.RemoteObject {
    // Receive a message from the application and return the processing result to the client.
    onRemoteMessageRequest(code: number, data: rpc.MessageSequence, reply: rpc.MessageSequence,
      option: rpc.MessageOption) {
      try {
        if (code === REQUEST_CODE) {
          // Receive the data sent from the application.
          // When the application calls data.writeString() multiple times to write data, the driver can receive the corresponding data by calling data.readString() for multiple times.
          let optFir: string = data.readString();
          // The driver returns the data processing result to the application.
          // In the example, "Hello" is received and "Hello World" is returned to the application.
          reply.writeString(optFir + ` World`);
        }
      } catch (err) {
        console.info('testTag', `onRemoteMessageRequest error code is: ${err.code} with info: ${err.message}`);
      }
      return true;
    }
  }
  ```
6. In the **DriverExtAbility.ets** file, add the import dependency for [DriverExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-driverextensionability). This package provides the **onInit()**, **onRelease()**, **onConnect()**, and **onDisconnect()** lifecycle callbacks. Define a custom class that inherits from [DriverExtensionAbility](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-app-ability-driverextensionability) and override the lifecycle callbacks as needed.
  ```
  export default class DriverExtAbility extends DriverExtensionAbility {
    onInit(want: Want) {
      console.info('testTag', `onInit, want: ${want.abilityName}`);
    }
  
    onRelease() {
      console.info('testTag', `onRelease`);
    }
  
    onConnect(want: Want) {
      console.info('testTag', `onConnect, want: ${want.abilityName}`);
      return new StubTest('test');
    }
  
    onDisconnect(want: Want) {
      console.info('testTag', `onDisconnect, want: ${want.abilityName}`);
    }
  
    onDump(params: Array<string>) {
      console.info('testTag', `onDump, params:` + JSON.stringify(params));
      return ['params'];
    }
  }
  ```
7. Register **DriverExtensionAbility** in the [**module.json5** file](https://developer.huawei.com/consumer/en/doc/doccenter-getting-started/module-configuration-file) of the module in the project. Set **type** to **driver** and **srcEntry** to the code path of **DriverExtensionAbility**.
  ```
  {
    "module": {
      "name": "entry",
      "type": "entry",
      "description": "$string:module_desc",
      "mainElement": "EntryAbility",
      "deviceTypes": [
        "default"
      ],
      "requestPermissions": [
        {
          "name": "ohos.permission.ACCESS_EXTENSIONAL_DEVICE_DRIVER" // Peripheral-specific permission, which is mandatory.
        },
        {
         "name": "ohos.permission.ACCESS_DDK_DRIVERS"
        }
      ],
      "deliveryWithInstall": true,
      "installationFree": false,
      "pages": "$profile:main_pages",
      "abilities": [
        {
          "name": "EntryAbility",
          "srcEntry": "./ets/entryability/EntryAbility.ets",
          "description": "$string:EntryAbility_desc",
          "icon": "$media:layered_image",
          "label": "$string:EntryAbility_label",
          "startWindowIcon": "$media:startIcon",
          "startWindowBackground": "$color:start_window_background",
          "exported": true,
          "skills": [
            {
              "entities": [
                "entity.system.home"
              ],
              "actions": [
                "ohos.want.action.home"
              ]
            }
          ]
        }
      ],
      "extensionAbilities": [
        {
          "name": "DriverExtAbility",
          "icon": "$media:startIcon",
          "description": "driver",
          "type": "driver",
          "exported": true,
          "srcEntry": "./ets/driverextability/DriverExtAbility.ets",
          "metadata": [
            {
              "name": "bus", // Bus, which is mandatory.
              "value": "USB"
            },
            {
              "name": "desc", // Driver description, which is optional.
              "value": "the sample of driverExtensionAbility"
            },
            {
              "name": "vendor", // Driver vendor name, which is optional.
              "value": "string"
            },
            {
              "name": "vid", // List of USB vendor IDs. Enter a hex value. Here, the value is the hex value of 4817.
              "value": "0x12D1"
            },
            {
              "name": "pid", // List of USB product IDs. Enter a hex value. Here, the value is the hex value of 4258.
              "value": "0x10A2"
            },
            {
              "name": "launchOnBind", // Whether to enable delayed driver startup. This parameter is optional. The value **true** indicates delayed startup, and the value **false** indicates immediate startup. The value is **false** by default if the specified value is incorrect or the value is left unspecified.
              "value": "true"
            },
            {
              "name": "ohos.permission.ACCESS_DDK_ALLOWED", // Whether to allow DDK access. This parameter is optional. The value **true** indicates that DDK access is allowed, and the value **false** indicates the opposite. The default value is **false** if the specified value is incorrect or the value is left unspecified.
              "value": "true"
            }
          ]
        }
      ]
    }
  }
  ```
8. After completing development of the client and driver sample code, import the HAP to the device by following instructions in [Running Your App/Atomic Service on a Local Real Device](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-run-device), and run **Hello** in the HAP to check whether **Hello world** is displayed. If yes, the IPC communication is ready for use.

#### Driver Development

Currently, **DriverExtensionAbility** provides four capabilities: HidDdk, UsbDdk, USBSerialDDK, and ScsiPeripheralDDK, which are used to develop dedicated drivers for extended peripherals. For details, see:

- [HID DDK Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/hid-ddk-guidelines)
- [USB DDK Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/usb-ddk-guidelines)
- [USB Serial DDK Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/usb-serial-ddk-guidelines)
- [SCSI Peripheral DDK Development](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/scsi-peripheral-ddk-guidelines)

#### Application Signing

Configure the permission before enabling automatic signing.

You need to configure a signature file for your application to run on a device. Besides, to develop a peripheral driver client, you need to declare the **ohos.permission.ACCESS_EXTENSIONAL_DEVICE_DRIVER** permission for the peripheral.

- ohos.permission.ACCESS_EXTENSIONAL_DEVICE_DRIVER
  To obtain authorization on this access permission, [declare it](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions) in the **requestPermissions** field in the **module.json5** file.
- ohos.permission.ACCESS_DDK_DRIVERS
  1. Declare permissions in the requestPermissions tag of the module.json5 configuration file. For details, see Declaring Permissions.
  2. Modify the acls field in the HarmonyAppProvision configuration file to request permissions via ACL. For details, see Requesting Restricted Permissions.

After the permission is configured, you can sign the app by referring to [Signing Your App/Service Automatically](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-signing-auto).
