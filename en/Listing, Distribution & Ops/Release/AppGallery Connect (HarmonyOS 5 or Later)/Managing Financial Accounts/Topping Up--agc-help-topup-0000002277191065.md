---
title: "Topping Up"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-topup-0000002277191065
fileName: agc-help-topup-0000002277191065
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Managing Financial Accounts"
updated: "2025-12-23 03:00:09"
---
# Topping Up

If you are an enterprise developer and want to use paid services in AppGallery Connect, top up your account on HUAWEI Developers to ensure that there is a sufficient balance.

#### Before You Start

If this is your first time to top up your account, [enable Payment Service](https://developer.huawei.com/consumer/en/doc/start/payment-service-0000001052865979) first. Currently, the prepaid model is only supported for enterprise developers, with deductions made from their top-up accounts. Post-payment is not supported.

![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251223110008.84810917163842693372008263088313:50001231000000:2800:3D236E83EEE86EE8166D853A27DCE611B13DF7AF12BAD82B015AACD7AC78D7F3.png)

- Ensure that your developer account name is the same as the enterprise full name used during identity verification.
- Ensure that your bank account name is the same as the enterprise full name used during identity verification, so HUAWEI Developers can initiate refunds correctly when needed. HUAWEI Developers will not be liable for any refund failures if your bank account name is incorrect.

#### Procedure

1. Go to the top-up page using either of the following methods:
  - Sign in to HUAWEI Developers, click Console, and go to My accounts > Prepaid.
  - Sign in to AppGallery Connect, go to Account center > Account overview, and click Top up in the upper right corner to access the HUAWEI Developers website.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251223110008.47878575951392772745735494003354:50001231000000:2800:80AD5B337560C14BAB22DBBFE3EFF761EBAE60AEEA8879FB4EE70C7234569D0C.png)
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251223110009.75032076357185936402116147559657:50001231000000:2800:9E1A1ABA9E38D37D0300C3B866F1A3715DB694E40FC36DBFC663AA6722C07384.png)
  If you are using the Team Account feature, you can go to the top-up page of HUAWEI Developers from AppGallery Connect only as the account holder.
2. Select the desired account based on your registration region and click Top up. If you are registered in the Chinese mainland, select Account (Chinese mainland). Otherwise, select Account (outside Chinese mainland).
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251223110009.62848286770152492176510076825204:50001231000000:2800:8117D6F9FFA91369CD0F315071C473D68B91A375186894DFCF04D56FBACC51E0.png)
  - Balances cannot be transferred between the two accounts. Please make the selection with caution.
  - The offline bank accounts used for receiving payments differ between the two types of top-up accounts. You can check the detailed account information in Recipient bank account info.
  ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251223110009.44668815449250768861267294480813:50001231000000:2800:EBB85A605F4D67C381F3A6FDC1720D675857A9ACAE995006793E5E663F593A2C.png)
3. Configure top-up information in the Top up account window.
  - Chinese mainland
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251223110009.46021286646844883725581911358488:50001231000000:2800:2792BB0E12EECA61C2464F77FF0C9A5F9532AA8999D18EC694F8CF5A0BCA59DC.png)![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251223110009.72812033704983470944367015304049:50001231000000:2800:B1FBD91DACCC3306FA920EF2FFA274EBAEB6C14AEFFB233CDCEE96BD145E1932.png)![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251223110009.22278969021846676350732130379446:50001231000000:2800:9575FB24945468CC271EAD22FAC1608774F1867EF1AF5A86C81299DBC28586B1.png)
    | Parameter | Description |
    | --- | --- |
    | Amount($) | Enter a top-up amount. |
    | Invoice header | Your enterprise name used for identity verification is used and cannot be changed. To view or edit other invoice information, click **View/Modify invoice info**. |
    | Payment method | **Offline**: You will need to initiate an offline bank transfer for the top-up. Specify the business and purpose of the payment in the bank transfer remarks, for example, to purchase Huawei Mobile Services. If the number of characters is limited, enter your developer account preferentially. If your transfer remarks are correctly provided, your payment will be received in two working days. (In the case of holidays, top up your account three working days in advance.) |
    | Recipient bank account info | Recipient bank account information. |
    | Upload proof of payment | Upload proof of payment as prompted. The payer name must be the same as the invoice header and legal entity name. |
  - Outside the Chinese mainland
    ![](https://alliance-communityfile-drcn.dbankcdn.com/FileServer/getFile/cmtyPub/011/111/111/0000000000011111111.20251223110009.54314925868781390215727232463805:50001231000000:2800:BC945C4DB7E58B19E5249DCA9F79C6A0859085C8DB8249F48A6E3A0E1B5ADC19.png)
    | Parameter | Description |
    | --- | --- |
    | Default region | The options are as follows: EuropeAsia, Africa, and Latin America |
    | Amount($) | Enter a top-up amount. |
    | Entrusted payment | Select whether to entrust payment. |
    | Entrustee name | Enter an entrustee name. This parameter is mandatory only when **Entrusted payment** is set to **Yes**. |
    | Entrustee country/region | Select the registration country/region of the entrustee. This parameter is mandatory only when **Entrusted payment** is set to **Yes**. |
    | Entrusted payment agreement | Upload the entrusted payment agreement as prompted by the template. This parameter is mandatory only when **Entrusted payment** is set to **Yes**. |
    | Invoice header | Your enterprise name used for identity verification is used and cannot be changed. To view or edit other invoice information, click **View/Modify invoice info**. |
    | Payment method | **Offline**: You will need to initiate an offline bank transfer for the top-up. Specify the business and purpose of the payment in the bank transfer remarks, for example, to purchase Huawei Mobile Services. If the number of characters is limited, enter your developer account preferentially. If your transfer remarks are correctly provided, your payment will be received in two working days. (In the case of holidays, top up your account three working days in advance.) |
    | Proforma invoice | This invoice is only used as a payment voucher for bank payment and does not have the same legal effect as an official reimbursement invoice. Select **Direct payment** or **Apply for proforma invoice**. |
    | Recipient bank account info | Recipient bank account information. |
    | Upload proof of payment | Upload proof of payment as prompted. The payer name must be the same as the invoice header and legal entity name. |
4. Click Submit.
