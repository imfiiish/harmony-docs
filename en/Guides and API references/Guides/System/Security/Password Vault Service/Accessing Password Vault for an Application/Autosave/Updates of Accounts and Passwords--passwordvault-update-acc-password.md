---
title: "Updates of Accounts and Passwords"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/passwordvault-update-acc-password
fileName: passwordvault-update-acc-password
lang: en
section: "Guides and API references > Guides > System > Security > Password Vault Service > Accessing Password Vault for an Application > Autosave"
updated: "2026-12-02 11:53:25"
---
# Updates of Accounts and Passwords

During autosave of an account and password, if the same account already exists in **Password Vault**, a dialog box will be displayed, asking the user whether to update password. The user can tap **Update** to update the password for that account in **Password Vault**.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/40/v3/R-y2_zaxSJSB92KL4ojyAQ/en-us_image_0000002828669599.png?HW-CC-KV=V1&HW-CC-Date=20261205T130431Z&HW-CC-Expire=31536000000&HW-CC-Sign=AAEFE255D2282677BF2F237948C7383071DB21D4EEA1C7EC88D81CEFEA6C9013)

A password update is triggered when users change a password or manually enter a password for a saved account during login.

For details about the login scenario, see [Login](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/passwordvault-save-acc-password#login). The following describes how to change the account password.

The trigger conditions and precautions are the same as those in [Autosave of Accounts and Passwords](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/passwordvault-save-acc-password).

#### Password Change

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/33/v3/VQL757kcSHG0vtK27ECjlg/en-us_image_0000002800269716.png?HW-CC-KV=V1&HW-CC-Date=20261205T130431Z&HW-CC-Expire=31536000000&HW-CC-Sign=A016CFACD86CED2FA4161AB19F4D4098B8C305FCBB94132D800A378EE45E42DF)

Example:

```
@Entry
@Component
struct RegisterExample {
  pathInfos: NavPathStack = new NavPathStack();
  @State ReserveAccount: string = '';
  @State ReservePassword: string = '';
  @State enAbleAutoFill: boolean = true;

  onBackPress() {
    // Set enAbleAutoFill to false to disable the autofill feature when navigating back due to unsuccessful login or other transitions.
    this.enAbleAutoFill = false;
    return false;
  }

  @Builder
  PageMap(name: string) {
    if (name === 'register_result_page') {
      RegisterResultPage()
    }
  }

  build() {
    Navigation(this.pathInfos) {
      Column() {
        Text('Change password')
          .commonTitleStyles()

      TextInput({ placeholder: 'Username' })
          .commonInputStyles()
           .type(InputType.USER_NAME) // The USER_NAME attribute is used for the username text box.
          .onChange((value: string) => {
            this.ReserveAccount = value;
          })

      TextInput({ placeholder: 'Password' })
          .showPasswordIcon(true)
          .commonInputStyles()
          .type(InputType.Password)
          .onChange((value: string) => {
            this.ReservePassword = value;
          })

      TextInput({ placeholder: 'New password' })
          .showPasswordIcon(true)
          .commonInputStyles()
          .type(InputType.NEW_PASSWORD) // The NEW_PASSWORD attribute is used to trigger strong password generation.
          .enableAutoFill(this.enAbleAutoFill)
          .passwordRules('begin:[upper],special:[yes],len:[maxlen:32,minlen:12]')
          .onChange((value: string) => {
            this.ReservePassword = value;
          })

        Button('Page redirection')
          .commonButtonStyles()
          .enabled((this.ReserveAccount !== '') && (this.ReservePassword !== ''))
          .onClick(() => {
            this.pathInfos.pushPathByName('register_result_page', null)
          })

        Button('Page redirection(Disable autofill before redirection)')
          .commonButtonStyles()
          .enabled((this.ReserveAccount !== '') && (this.ReservePassword !== ''))
          .onClick(() => {
            this.enAbleAutoFill = false;
            this.pathInfos.pushPathByName('register_result_page', null)
          })
      }
    }
    .navDestination(this.PageMap)
    .height('100%')
    .width('100%')
  }
}

@Component
struct RegisterResultPage {
  pathInfos: NavPathStack = new NavPathStack();

  build() {
    NavDestination() {
      Column() {
        Text("Result Page").commonTitleStyles()
      }.width('100%').height('100%')
    }.title("Result Page")
    .onReady((context: NavDestinationContext) => {
      this.pathInfos = context.pathStack;
    })
  }
}

@Extend(Text)
function commonTitleStyles() {
  .fontSize(24)
  .fontColor('#000000')
  .fontWeight(FontWeight.Medium)
  .margin({ top: 24, bottom: 16 })
}

@Extend(TextInput)
function commonInputStyles() {
  .placeholderColor(0x182431)
  .width('100%')
  .opacity(0.6)
  .placeholderFont({ size: 16, weight: FontWeight.Regular })
  .margin({ top: 16 })
}

@Extend(Button)
function commonButtonStyles() {
  .width('100%')
  .height(40)
  .borderRadius(20)
  .margin({ top: 24 })
}
```
