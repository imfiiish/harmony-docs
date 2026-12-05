---
title: "User Management"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-ohpm-user-management
fileName: ide-ohpm-user-management
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Environment Setup > Creating a Project > Managing Modules > ohpm-repo: Private Repository Setup Tool > Functions"
updated: "2026-12-03 06:51:52"
---
# User Management

On the **User Manage** page, you can add, delete, and search for users, edit user information, change user types, and reset user passwords, as shown in the following figure.

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/e9/v3/5PgkFoHkQlWmFZ6qxxRuvQ/en-us_image_0000002821823421.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=0233D8A9B3449D19D1E135BB77B5229E4CCAFDBA5817C77FF71FD42B669804C0)

1. Click Add. In the displayed dialog box, configure Username (mandatory), Edit password and Confirm password (mandatory), Email address (optional), and Phone number (optional). The password will be forcibly reset upon the first login of a new user. After entering the user information, click Add to add a user, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/df/v3/9rLkl000TGiZGGm9Tf8OGQ/en-us_image_0000002792863488.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=BA6E1D09116AA01717A52298C32C995682054156AFA0A3915080EF238CCB1E26)
2. ohpm-repo 6.0.1 and later versions provide the button for editing user information (Edit user info).
  Click **Edit user info** and select the check box next to the email address or phone number to edit the email address or phone number of the user. Click **Yes** under the **Are you sure to modify the user info?** option. A password input box is displayed. Modifying information of other users by an administrator is a sensitive operation. Therefore, you must enter the password of the currently operating account for re-verification. The following figure shows the page effect.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a6/v3/TnnMK6xaRWagVmLzm4mdlw/en-us_image_0000002793023454.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=1FD90AC58AEDF27E6428D79794F42A6BF9710D095B1AB9332027CC8D1768F76A)
3. Click Edit Type. The Edit User Type dialog box is displayed. You can change the user type to Administrator or User. Click Confirm to change the user type. The password text box is displayed. The administrator needs to enter the password of the current user account for authentication because changing the user type of other users is a sensitive operation. The following figure shows the page effect.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/d0/v3/bUJFJeKZTS2dNXkn6VBxTw/en-us_image_0000002792863502.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=B95AB13E9E3405EC999A0F61324D2C5237C1A9048656D983678F45D2C29071AC)
4. Click Reset. The Reset dialog box is displayed. You can click Generate new password to generate a random new password for the user, and click the copy icon to copy the new password to the clipboard. (The password is reset only after you click Confirm.) Click Confirm to reset the password. The password text box is displayed. The administrator needs to enter the password of the current user account for authentication because resetting the password of other users is a sensitive operation. The following figure shows the page effect.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/ed/v3/kEdpRWJmQZmVxVqOYWAE8g/en-us_image_0000002821823397.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=2A483BE749BF005B22608C2F0326087D343BF467DEFDF86E5F07A3ABADF2158B)
5. Click Delete. A dialog box is displayed, asking you whether to delete the user. Click Yes to confirm deletion, and a password input box is displayed. Deleting users by an administrator is a sensitive operation. Therefore, you must enter the password of the currently operating account for re-verification. The following figure shows the page effect.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/09/v3/sHdNIWWUS065NEDnfPhn0A/en-us_image_0000002821743405.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=B326D5A8A15E9380D5405EFCFA5A8113079508B1E3A6964D01CB8A7E96AC486D)
  Deletion is prohibited if the user is the sole owner of any third-party package.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c2/v3/s_yXdfebR5SHqx2TpneOhw/en-us_image_0000002821743401.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=7E1DAE70A34442EC027F33668C070BB156E09DEFE5243F482BD3187D087118D0)
6. Click the search box to search for users by specifying the user type (system administrator or regular user) and performing a fuzzy match on the user name. The following figure shows the search page (with the user type set to Admin and the user name set to admin).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/3c/v3/Dl18t6dJT_iQx6dqOlxnSg/en-us_image_0000002792863506.png?HW-CC-KV=V1&HW-CC-Date=20261205T130356Z&HW-CC-Expire=31536000000&HW-CC-Sign=18A1844998BDEA13C033AE957D1AFD58C31503D8FA9CCBC04BF8C7A212357E89)
