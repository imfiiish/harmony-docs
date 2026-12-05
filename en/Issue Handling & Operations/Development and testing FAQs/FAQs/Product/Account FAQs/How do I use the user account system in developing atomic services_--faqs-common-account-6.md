---
title: "How do I use the user account system in developing atomic services?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-common-account-6
fileName: faqs-common-account-6
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > FAQs > Product > Account FAQs"
updated: "2025-11-18 08:00:04"
---
# How do I use the user account system in developing atomic services?

If you need to use the user account system in an atomic service, you can use a mobile number to associate a user account with a HUAWEI ID. This allows for sync and display of user data assets under the user account, providing better service and user experiences.

**Best Practices**

1. Associate an account via the mobile number.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251118160003.17421253422909358096825796765128:50001231000000:2800:76046A620BB4141A667853117BC855C05D11657BDF12634790CBA42B0AC0C5F6.jpg)
2. If a user account has mobile number, email address, and employee ID, use the mobile number preferentially to associate the account with the HUAWEI ID.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251118160003.28746242582334317182971704654102:50001231000000:2800:8B56CB6F0B8D44A7CED3CEAA87D3372A3582C67C6E1CB4E2A9B6F1AF44085A95.jpg)

**NOTE**: In the HUAWEI ID system of atomic services, you must use standard UI terms on account-related pages. Avoid using "register", "log in", and "log out", which may cause misunderstanding in the multi-account system. Instead, use "create" (for example, synchronize XX Hotel member account assets or create a XX Hotel member account), "associate" (for example, associate XX Hotel member account and associate XX application account), and "disassociate" in account-related descriptions.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251118160003.70084292401877009863780949572998:50001231000000:2800:1995D5D37084C5354A204D5DC6DC3CAF362830E90CF2D64D4A7C26E97BAF5085.jpg)

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251118160003.77565251344343601189605104506295:50001231000000:2800:2F38E5D43A00E5F393BEFAF314395DB5F790AD6E83994C31D61EC9AF8A5A651F.jpg)

The following table lists the design specifications.

**Table Account design specifications**

|  |  |  |  |
| --- | --- | --- | --- |
| **Category** | **Definition** | **Application Scenario** | **Usage and Suggestions** |
| Login | Before using any atomic service, users must log in with their HUAWEI IDs on their devices. When building the user system, you must use the login capability officially provided by Huawei to obtain the user identity mapping to a HUAWEI ID and create atomic service user accounts. | When a user opens an atomic service, silent login with HUAWEI ID is completed automatically. | When the user agrees to the user privacy statement during the first access to an atomic service, the login API is called to complete silent login with a HUAWEI ID and obtain the user identity information **UnionID** and **OpenID** for subsequent services. Do not use "Log In" on the UI. Use "associate" instead. |
| Logout | Do not design any operations related to logging out of HUAWEI IDs. HarmonyOS only allows users to log out of HUAWEI IDs through **Settings**. After users log out of their HUAWEI IDs, all atomic services cannot be used. | Users log out of HUAWEI IDs through **Settings**. | Atomic services employ silent login with a HUAWEI ID. Avoid using "log out" for atomic services. Use "disassociate" on the page for logging out of the account associated with a HUAWEI ID. |
| Authorizing mobile numbers | In some cases, a user's UnionID and OpenID alone cannot meet service requirements. The user is required to authorize the access to the mobile number. Only after the user's consent can the mobile number, which has been verified by the platform, be provided. | Scenarios involving mobile number authorization include takeout, online car-hailing, payment, and user account association. | Users are naturally resistant to requests for sensitive information such as mobile numbers. You are advised to ask for mobile number authorization only when it is truly needed to fulfill the service and when the user's intentions are clearly aligned with using the service. |
| Associating an account or membership | Associate a user's account in the user account system with the Huawei UnionID via a mobile number. The association allows for sync of the user information and data assets on another platform or client to the current atomic service. | The user needs to use an existing mini app, for example, Nayuki, in an atomic service. | In the appropriate service process or on the **Me** page, call the **Button** component provided by Scenario Fusion Kit for mobile number authorization to launch the standard mobile number authorization page. Then, the mobile number authorized by the user is used as the medium to associate the user account with HUAWEI ID. |
| Disassociate a user account from a HUAWEI ID | Exit the user account associated with a HUAWEI ID. | The user needs to exit the account associated with their HUAWEI ID. | After the user exits the associated account, the data assets and membership benefits under the account will no longer be displayed on the UI. To display the information, you need to associate the user account first. |
| Switching an account | Switch from the user account associated with a HUAWEI ID to another account. | The user needs to switch to another account in an atomic service. | Disassociate the current user account and then associate a new user account with the HUAWEI ID. You can call the **Button** component provided by Scenario Fusion Kit for mobile number authorization to launch the standard mobile number authorization page for the user to select the mobile number to be associated. |
