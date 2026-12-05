---
title: "Autofill of Accounts and Passwords"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/passwordvault-autofill-acc-password
fileName: passwordvault-autofill-acc-password
lang: en
section: "Guides and API references > Guides > System > Security > Password Vault Service > Accessing Password Vault for an Application > Autofill"
updated: "2026-12-02 11:53:22"
---
# Autofill of Accounts and Passwords

Password Vault allows autofill of the saved username and password when a user logs in to an application or changes the password.

**Trigger conditions and precautions:**

- The lock screen password has been set, and **Save & autofill** has been enabled in **Password Vault**.
- The page has two **TextInput** components, with **type** set to **InputType.USER_NAME** for username input and to **InputType.password** for common password input.
  For details, see [Description of input box types](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/passwordvault-quick-adaptation#constraints).
- The **enableAutoFill** attribute of the **TextInput** component is set to **true** (default).
- The username and password of the current application are stored in **Password Vault**.
- When a user taps the username or password input box for the first time, an autofill dialog box is displayed.

#### Login

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/56/v3/f31-cAqBSXuV42s9UqDLAQ/en-us_image_0000002800109780.png?HW-CC-KV=V1&HW-CC-Date=20261205T130431Z&HW-CC-Expire=31536000000&HW-CC-Sign=1FFE5FF2C4FF50C2EA3CED088EA698360B02E551562D095E872551DBC97B5DC4)

Example:

```
@Entry
@Component
struct LoginExample {
  pathInfos: NavPathStack = new NavPathStack();
  @State ReserveAccount: string = '';
  @State ReservePassword: string = '';

  @Builder
  PageMap(name: string) {
    if (name === 'home_page') {
      HomePage()
    }
  }

  build() {
    Navigation(this.pathInfos) {
      Column() {
      Text("Account login")
          .commonTitleStyles()

      TextInput({ placeholder: 'Account' })
          .commonInputStyles()
           .type(InputType.USER_NAME)// The USER_NAME attribute is used for the username text box.
          .onChange((value: string) => {
            this.ReserveAccount = value;
          })

      TextInput({ placeholder: 'Password' })
          .showPasswordIcon(true)
          .commonInputStyles()
          .type(InputType.Password)// The Password attribute is used for the password text box.
          .onChange((value: string) => {
            this.ReservePassword = value;
          })

        Button('Log in')
          .commonButtonStyles()
          .enabled((this.ReserveAccount !== '') && (this.ReservePassword !== ''))
          .onClick(() => {
            this.pathInfos.pushPathByName('home_page', null)
          })
      }
    }
    .navDestination(this.PageMap)
    .height('100%')
    .width('100%')
  }
}

@Component
struct HomePage {
  pathInfos: NavPathStack = new NavPathStack();

  build() {
    NavDestination() {
      Column() {
        Text("Home Page").commonTitleStyles()
      }.width('100%').height('100%')
    }.title("Home Page")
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

#### Password Change

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/95/v3/pwSSPdoETFqI95JKvRvSsw/en-us_image_0000002828549675.png?HW-CC-KV=V1&HW-CC-Date=20261205T130431Z&HW-CC-Expire=31536000000&HW-CC-Sign=1BB77A3BDE0E0731D4A8E3E9685026694BB3E01553856FFA3383B2A177D28953)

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

      TextInput({ placeholder: 'Account' })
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
