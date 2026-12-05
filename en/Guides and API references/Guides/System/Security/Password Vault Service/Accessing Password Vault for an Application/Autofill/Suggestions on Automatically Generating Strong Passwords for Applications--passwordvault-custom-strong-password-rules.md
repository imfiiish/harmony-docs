---
title: "Suggestions on Automatically Generating Strong Passwords for Applications"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/passwordvault-custom-strong-password-rules
fileName: passwordvault-custom-strong-password-rules
lang: en
section: "Guides and API references > Guides > System > Security > Password Vault Service > Accessing Password Vault for an Application > Autofill"
updated: "2026-12-02 11:53:28"
---
# Suggestions on Automatically Generating Strong Passwords for Applications

Strong passwords described in this document refer to the strong passwords recommended for users in the strong password autofill scenario of Password Vault. A strong password must contain uppercase letters, lowercase letters, and digits. It must be complex and difficult to crack.

If you do not specify a password rule, or the password rule specified is invalid or does not comply with the specifications, Password Vault generates a strong password that meets the conditions specified based on the [default rules](#using-default-strong-password-rules). You can specify strong password rules within the allowed range. For details, see [Customizing Strong Password Rules](#customizing-strong-password-rules).

#### Using Default Strong Password Rules

If no rule is specified or the specified password rule does not meet the specifications, a strong password is generated based on the following default rules:

- The password must start with a letter.
- The password must contain uppercase letters, lowercase letters, and digits.
- The password must contain 16 characters.

#### Customizing Strong Password Rules

You can set the **passwordRules** attribute of the new password text box to specify strong password rules.

A strong password must contain uppercase letters, lowercase letters, and digits. You can set restrictions on strong passwords according to the following instructions.

A strong password rule contains three attributes, as described below.

You can select any of the attributes or their combinations (separated by commas) in any sequence. However, in one rule, use an attribute only once.

Strictly follow the description to write each attribute field. Otherwise, the specified rule does not take effect.

- **"begin"**
  Indicates the type of the first character in a strong password. The following table lists the options. This field can be left empty. If this field is set to a value that is not listed in the following table, the default rule is used.
  | Option | Description |
  | --- | --- |
  | upper | Start with an uppercase letter. |
  | lower | Start with a lowercase letter. |
  | digit | Start with a digit. |
  | Leave it empty | If this parameter is left empty, the value starts with any letter or digit. |
  Format example:
  ```
  begin:[upper]
  ```
- **"special"**
  Indicates whether a strong password can contain special characters. If special characters are required, set this parameter to **yes**. If special characters are not required, leave this parameter empty.
  If this parameter is set to **yes**, the generated strong password contains at least one special character. The special character will not appear at the beginning of the strong password.
  A strong password may contain the following special characters: !@#$%^&*
  Format example:
  ```
  special:[yes]
  ```
- **"len"**
  Indicates the length of a strong password. Password Vault allows a strong password to contain 12 to 32 characters.
  The **len** attribute provides three options.
  | Option | Description |
  | --- | --- |
  | fixedlen | Fixed length. |
  | minlen | Minimum length. |
  | maxlen | Maximum length. |
  You can specify the length of a strong password in either of the following ways. If the password length specified is not within the valid range (12 to 32 characters), the password length is invalid and the system uses the default length (16 characters).
  1. Only **fixedlen** is set. In this case, the length of a strong password is the value of **fixedlen**.
    ```
    len:[fixedlen:16]
    ```
  2. Only **minlen** is set. In this case, the length of a strong password is random. The minimum length is the value of **minlen**, and the maximum length is 32 characters.
    ```
    len:[minlen:15]
    ```
  3. Only **maxlen** is set. In this case, the length of a strong password is random. The minimum length is 12 characters, and the maximum length is the value of **maxlen**.
    ```
    len:[maxlen:28]
    ```
  4. Both **maxlen** and **minlen** are set. The value of **minlen** must be smaller than that of **maxlen**. In this case, the length of a strong password is random. The minimum length is the value of **minlen**, and the maximum length is the value of **maxlen**.
    ```
    len:[minlen:13,maxlen:18]
    ```
  5. If the **len** attribute is not specified, the default length of a strong password is 16 characters.

#### Example of Customized Rules

Examples of valid password rules:

| Strong Password Rule | Description |
| --- | --- |
| begin:[upper],special:[yes],len:[maxlen:32,minlen:12] | The password starts with an uppercase letter and contain uppercase letters, lowercase letters, digits, and special characters. The password length ranges randomly from 12 to 32 characters. |
| begin:[lower],special:[yes],len:[maxlen:14] | The password starts with a lowercase letter and contain uppercase letters, lowercase letters, digits, and special characters. The password length ranges randomly from 14 to 32 characters. |
| begin:[digit],special:[yes],len:[fixedlen:15] | The password starts with a digit and contains 15 characters, including uppercase letters, lowercase letters, digits, and special characters. |
| begin:[upper] | The password starts with an uppercase letter and contains 16 characters, including uppercase letters, lowercase letters, and digits. |
| special:[yes] | The password starts with a letter or digit and contains 16 characters, including uppercase letters, lowercase letters, digits, and special characters. |
| len:[fixedlen:15] | The password starts with a letter or digit and contains 15 characters, including uppercase letters, lowercase letters, and digits. |
| begin:[upper],special:[yes] | The password starts with an uppercase letter and contains 16 characters, including uppercase letters, lowercase letters, digits, and special characters. |
| begin:[lower],len:[maxlen:25,minlen:12] | The password starts with a lowercase letter and contain uppercase letters, lowercase letters, and digits. The password length ranges randomly from 12 to 25 characters. |
| special:[yes],len:[fixedlen:15] | The password starts with a letter or digit and contains 15 characters, including uppercase letters, lowercase letters, digits, and special characters. |

Examples of invalid password rules:

| Invalid Strong Password Rule | Cause |
| --- | --- |
| begin:[uppper] | **upper** is misspelled as **uppper**. |
| began:[upper] | **begin** is misspelled as **began**. |
| len:[15] | The syntax is incorrect. Three length options are not used. |
| len:[fixedlen:15,maxlen:18] | The syntax is incorrect. The **fixedlen** and **maxlen** attributes cannot be used together. |
| len:[maxlen:15,minlen:18] | The values are incorrect. The value of **maxlen** cannot be smaller than that of **minlen**. |

#### Example Code

```
TextInput({ placeholder: 'New password' })
 .enableAutoFill(true)
 .type(InputType.NEW_PASSWORD)
 .passwordRules('begin:[lower],special:[yes],len:[maxlen:32,minlen:12]')
 .placeholderColor(0x182431)
 .width('100%')
 .opacity(0.6)
 .showPasswordIcon(true)
 .placeholderFont({ size: 16, weight: FontWeight.Regular })
 .margin({ bottom: 36 })
```
