---
title: "About This Kit"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/contacts-intro
fileName: contacts-intro
lang: en
section: "Guides and API references > Guides > Application Services > Contacts Kit"
updated: "2026-12-02 11:48:09"
---
# About This Kit

The Contacts Kit allows users to add, delete, modify, and query contacts easily. It provides a series of APIs for you to quickly integrate contact management functions into your applications.

For details, see [@ohos.contact (Contacts)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-contact).

#### Available Capabilities

Using the Contacts Kit, you can manage contacts, including adding, deleting, modifying, and querying contact information. You can also use the Picker function to open the contact list.

The following capabilities are opened to all applications:

- Contact Selection with Picker

The following capabilities are restrictedly opened to third-party applications:

The capability is subject to use in the [specified scenarios](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/restricted-permissions#ohospermissionwrite_contacts) and is generally not provided for third-party applications. You need to declare the ohos.permission.WRITE_CONTACTS permission to use this capability. For details, see [Requesting Restricted Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions-in-acl).

- Contact Management

#### Contact Selection with Picker

Generally, an app must have permission to access the system **Contacts**. When the user selects a contact, the Picker displays the contact list, directing the user to complete the operation. The app does not need to apply for the permission.

1. Import the related modules.
  ```
  import { contact } from '@kit.ContactsKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. Call the contact API to display the contact list, and click the desired contact.
  ```
  contact.selectContacts({
    isMultiSelect:false
  }, (err: BusinessError, data) => {
      if (err) {
        console.error('selectContact callback, errCode:' + err.code + ', errMessage:' + err.message);
          return;
      }
      console.info(`selectContact callback: success data->${JSON.stringify(data)}`);
  });
  ```
3. View the returned contact data.

#### Contact Management (Restricted Permission)

To implement contact management for an application, use the **permissions** API to request for the contact editing permission.

1. Declare the required permission:

The capability is subject to use in the [specified scenarios](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/restricted-permissions#ohospermissionwrite_contacts) and is generally not provided for third-party applications. You need to declare the ohos.permission.WRITE_CONTACTS permission to use this capability. For details, see [Requesting Restricted Permissions](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/declare-permissions-in-acl).

1. Include an array of required permissions in **Permissions**.
2. Perform the corresponding operation on the contact.
  ```
  // Sample code.
  import { common, abilityAccessCtrl, Permissions, PermissionRequestResult } from '@kit.AbilityKit';
  import { contact } from '@kit.ContactsKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  @Entry
  @Component
  struct Contact {
    addContactByPermissions() {
      // Obtain the context within the component and ensure that this.getUIContext().getHostContext() returns UIAbilityContext.
      let context = this.getUIContext().getHostContext() as common.UIAbilityContext;
      const permissions: Array<Permissions> = ['ohos.permission.WRITE_CONTACTS'];
      const contactInfo: contact.Contact = {
        name: { fullName: 'Wang Xiaoming' },
        phoneNumbers: [{ phoneNumber: '139xxxxxxxx' }]
      };
      abilityAccessCtrl.createAtManager().requestPermissionsFromUser(context, permissions).
        then((result: PermissionRequestResult) => {
         if (result.authResults[0] !== 0) { // 0 indicates that the permission request is successful, and any other non-zero value indicates that the request failed.
           console.error('request contact permissions failed');
           return;
         }
         contact.addContact(context, contactInfo).then((data) => {
           console.info(`Succeeded in adding Contact. data: ${JSON.stringify(data)}`);
         }).catch((err: BusinessError) => {
           console.error(`Failed to add Contact. Code: ${err.code}, message: ${err.message}`);
         });
       }).catch((err: BusinessError) => {
           console.error(`Failed to createAtManager. Code: ${err.code}, message: ${err.message}`);
       });
    }
  
    build() {
      Row() {
        Column() {
          Button('Add contacts')
            .onClick(() => {
              this.addContactByPermissions();
            })
        }
        .width('100%')
      }
      .height('100%')
    }
  }
  ```
