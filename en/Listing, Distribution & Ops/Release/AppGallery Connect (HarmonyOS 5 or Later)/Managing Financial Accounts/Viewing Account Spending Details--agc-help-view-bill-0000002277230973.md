---
title: "Viewing Account Spending Details"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-view-bill-0000002277230973
fileName: agc-help-view-bill-0000002277230973
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Managing Financial Accounts"
updated: "2025-10-15 08:58:08"
---
# Viewing Account Spending Details

With Payment Service of AppGallery Connect, you can view your spending details of all services or products, or by project, so you can keep yourself informed of your financial status.

#### Before You Start

- Register as an enterprise developer and complete identity verification.
- Enable Payment Service.

#### Checking the Account Spending Summary

1. Sign in to AppGallery Connect.
2. Click the drop-down arrow next to your account in the upper right corner, and then click Account center.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251015165806.47544889777437858690322084720815:50001231000000:2800:A476A29894E700C9F0F7DE6C5266531F9235492EC2816F548B30DC2BFFE8BD31.png)
3. Go to Fees > Account overview and check your spending summary. On the page, you can:
  - Check account information including your balance.
  - View bill details.
  - Export bills.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251015165807.11894417439361899070428809786798:50001231000000:2800:2AA871C1875C7D83F577BDFC995FE3575C4FC7FA23149A5326674CEBCBE9B664.png)

#### Checking Account Information Including Your Balance

On the **Account overview** page, you can:

- View the account balance, available account balance, total spending amount of this month (excluding coupons), account arrears, used coupon amount of this month, and total quota of valid coupons (including used and unused ones).
  When fee deduction fails due to an insufficient account balance, AppGallery Connect will send you an email notification.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251015165807.30141252992024251360777010092489:50001231000000:2800:33BBD9F618B8097DC362DECAC1167B17E175DABBB707633B18B68699CA179E60.png)
  If you are an individual developer, the preceding data is displayed as 0.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251015165807.22282739204145443061994937657055:50001231000000:2800:4F6E87EBB577F6DB5F70D701E821BA5ED2119DF31ED6F607F073D23E76B8D6EE.png)

- Click Top up to top up your account on HUAWEI Developers.

#### Viewing Bill Details

On the

Account overview

page, you can also query bills by time period (up to 90 days), product, service, or bill status.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251015165807.10503607117474521825379131233324:50001231000000:2800:FC840B90775745340BCA911A50915BED734AD7F68CE5947C4F0223EA5B1BD399.png)

The account bill list displays only the projects with consumption.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251015165807.85337058368236112659389283981663:50001231000000:2800:631D97940DCCC31E267A43604FF3A497D41DDBE5BDE913352493D53DB1872C29.png)

Each consumption record contains the items listed in the table below.

| Item | Description |
| --- | --- |
| Product | Purchased product. |
| Service | Service to which a purchased product belongs. |
| Billing item | Charging factor of a purchased product. |
| Used | Service usage. |
| List price | Product price. |
| Amount due | Amount that needs to be paid after discounts have been applied. |
| Offer | Coupon discount. |
| Bill status | **Paid**: The product has been paid. **Unpaid**: The product has not been paid.**In arrears**: When the account balance is insufficient to cover the purchase, the product is in this state. When the account balance is sufficient, the system automatically settles the outstanding amount. If all the outstanding amounts are paid off, the bill status changes to **Paid**. |
| Project | Project for which the product was purchased. |
| Payment method | Payment method for the product, which can be **Balance**. |
| Order ID | Order ID generated for a product purchase. You can search orders by entering the exact order ID. Fuzzy search is not supported. |
| Used in | Country/region where a purchased product is used. |
| Billed | Time when a bill is generated. |
| Started/Ended | Local time when you start and stop consumption. |

#### Exporting Bills

You can export the queried bill reports to your local computer.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251015165807.43002784742568182674184644476057:50001231000000:2800:7C94564D15D6B3605303E9CE2B9212A9E6537A992A25F33D3226DC22E7323A0A.png)

Bills can be successfully exported up to five times in an hour, and a maximum of 2,000,000 records can be exported at a time.

1. On the Account overview page, click Export in the upper right corner of the bill list.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251015165807.61485886734543438930354469691690:50001231000000:2800:79A62027BCCC9BD2D9311F2B8C858F0D9EBA4478DC2DAEBD0CF5E0F96C8CF950.png)

1. Click View progress in the displayed dialog box or choose My exports in the navigation tree on the left to view the export result and download the exported files.
  If the number of data records is greater than 500,000, there are more than one Excel file in the exported ZIP package, and they are named by sequence number, for example,
  _0.xlsx
  ,
  _1.xlsx
  , and so on.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251015165807.13815879527554782195227461282256:50001231000000:2800:B192F3B2F8638012B4245EC184D7119EFB78FE2033667CA7D26C60E51232F16A.png)
  If the export task fails, there may be an issue with the environment and the operation times out. In this case, you are advised to try again. If the retry still fails, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/add/13?level2=111) to us.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251015165807.24220738608926683980313303355720:50001231000000:2800:658270806A91A707D39D1C1A3257056BD0A18C6DC4420285BEEB8871ADDF6E83.png)

#### Checking Project Bills

You can also check the project spending summary.

1. Sign in to AppGallery Connect and click Development and services.
2. Click your project card to go to the Project settings page.
3. Click the Project bills tab and:
  - Check the total project spending.
  - View the bill details of the current project.
  - Export bills.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251015165807.89276701868273135806470802834127:50001231000000:2800:793C32D934D852E396D6707DA8E2637CBE801DAA63FAB0241B5A6D1283D08AB9.png)

If multiple data processing locations are enabled, the displayed quota usage is the total quota usage at all these data processing locations.

#### Checking the Total Project Spending

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251015165807.05069409350118620395102066967337:50001231000000:2800:059B3AE93944672AEEFC3EB50E39F3A105A4D01DDE7DDAEC1D0E23671D53BD72.png)

If you are an individual developer, you cannot view the total spending (excluding coupons) and arrears of your account.

- At the top of the Project bills tab page, the total spending (excluding coupons) and account arrears are displayed.
  When fee deduction fails due to an insufficient account balance, AppGallery Connect will send you an email notification.
- Click My account to go to the Account overview page where you can check all account bills. For details, please refer to Checking the Account Spending Summary.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251015165807.35907692623391021925573696933187:50001231000000:2800:2DBBDA2C52D340A43E097F84C0BA4ABBB67DE8F6E9B73542E3B980FC4274443C.png)

#### Checking Project Bill Details

You can query bills of the current project by time period (up to 90 days), product, or bill status.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251015165807.60582551368507155839030816671414:50001231000000:2800:33E85410E45FEEA8EB7E59E88F6EFCC62D5973F29E64018363C60A9C1815E5FC.png)

Each consumption record contains the items listed in the table below.

| Item | Description |
| --- | --- |
| Product | Purchased product. |
| Service | Service to which a purchased product belongs. |
| Billing item | Charging factor of a purchased product. |
| Used | Service usage. |
| List price | Product price. |
| Amount due | Amount that needs to be paid after discounts have been applied. |
| Offer | Coupon discount. |
| Bill status | **Paid**: The product has been paid. **Unpaid**: The product has not been paid.**In arrears**: When the account balance is insufficient to cover the purchase, the product is in this state. When the account balance is sufficient, the system automatically settles the outstanding amount. If all the outstanding amounts are paid off, the bill status changes to **Paid**. |
| Project | Project for which the product was purchased. |
| Payment method | Payment method for the product, which can be **Balance**. |
| Order ID | Order ID generated for a product purchase. You can search orders by entering the exact order ID. Fuzzy search is not supported. |
| Used in | Country/region where a purchased product is used. |
| Billed | Time when a bill is generated. |
| Started/Ended | Local time when you start and stop consumption. |

#### Exporting Bills

You can export the queried project bill reports to your local computer.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251015165807.99449479141224246149969492482224:50001231000000:2800:521C46AB43C4F8189B6EAE265AC5F2876D513F945C7FBFC78807003E626A52F4.png)

Bills can be successfully exported up to five times in an hour, and a maximum of 2,000,000 records can be exported at a time.

1. On the Project bills page, click Export in the upper right corner of the bill list.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251015165807.74798636103430411120815307879523:50001231000000:2800:8C00400BB5A76895A734095E0D5AC84D69BC3D28236E0C701DF3607B454676AC.png)

1. Click View progress in the displayed dialog box to go to the My exports page where you can view the export result or download the exported files.
  You can also hover your pointer over the drop-down arrow next to your account in the upper right corner, and click **Account center**. Then go to **Fees** > **My exports** and view the download result.
  If the number of data records is greater than 500,000, there are more than one Excel file in the exported ZIP package, and they are named by sequence number, for example,
  _0.xlsx
  ,
  _1.xlsx
  , and so on.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251015165808.02977691595255559294724509118382:50001231000000:2800:9D3C7380C10EA007F870AB23431ACFD1CA17AEF05247B37DA9E37605A4FC98F3.png)
  If the export task fails, there may be an issue with the environment and the operation times out. In this case, you are advised to try again. If the retry still fails, [submit a ticket](https://developer.huawei.com/consumer/en/support/feedback/#/add/13?level2=111) to us.
  The exported project-level bill ZIP packages are named after the project ID, differentiated from the account-level bill files.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251015165808.08344353515031563211429864697740:50001231000000:2800:F160E1D9BA6D68E4179D2B72A3D621353868515918C5B8CD62C0D457EFDBDF1E.png)
