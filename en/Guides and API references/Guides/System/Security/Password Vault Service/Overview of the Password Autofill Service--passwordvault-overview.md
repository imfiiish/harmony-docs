---
title: "Overview of the Password Autofill Service"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/passwordvault-overview
fileName: passwordvault-overview
lang: en
section: "Guides and API references > Guides > System > Security > Password Vault Service"
updated: "2026-12-02 11:52:38"
---
# Overview of the Password Autofill Service

#### Function Overview

HarmonyOS provides the Password Vault feature, which delivers a seamless password-free login experience for users.

This feature allows easy generation, secure saving, and automatic filling of strong passwords with just a few taps during the registration or login in an application or browser. Users no longer need to remember or manually enter complex passwords, as the system offers centralized and robust password management.

Identity authentication is required for users to access their passwords or utilize the password autofill feature. The passwords are accessible only after the users enter correct passwords or complete fingerprint or facial authentication.

#### Scenario

The Password Vault feature can be used in the following scenarios:

- **Login**: If user account data is already saved in the password vault, the password autofill service is automatically provided. When manually entering the username and password during login, the user will be asked whether to save the entered password to the password vault.
- **Registration**: Strong password recommendation is automatically provided when a user sets a password during registration. The user can determine whether to use the recommended password. When successfully registering an account, the user is asked whether to save the password in password vault.
- **Account viewing**: Users can view details of all their saved accounts on the device.

The passwords generated during registration and login can be viewed on the **Password Vault** screen as follows: Choose **Settings** > **Privacy & security** > **Password Vault** and view all saved passwords after authenticating via the lock screen password or biometrics (fingerprint/facial recognition)

#### Architecture

The Password Vault feature leverages Asset Store Kit to save and protect user accounts and passwords, as shown in the following figure.

The system identifies the scenario (such as login, registration, or password change) based on user operations, and provides password-free login services accordingly.

The password autofill feature is implemented with user identity authentication. If a user specifies a particular account password for autofill, user identity authentication (lock screen password, fingerprint, or facial authentication) is performed to ensure that the right person accesses the right data.

**Figure 1** Password Vault architecture

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/57/v3/lhWYDBbKSHKkmc7KQceTew/en-us_image_0000002828669597.png?HW-CC-KV=V1&HW-CC-Date=20261205T130431Z&HW-CC-Expire=31536000000&HW-CC-Sign=F9337F198BBEE293E3C6882B418B03534EC5B8E6CCB7B65CCBB673246BE8166D)

#### Emulator Support

This module is not supported on the Emulator.
