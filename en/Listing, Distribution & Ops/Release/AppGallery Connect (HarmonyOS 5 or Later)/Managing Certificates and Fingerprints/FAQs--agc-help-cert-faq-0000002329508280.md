---
title: "FAQs"
source: https://developer.huawei.com/consumer/en/doc/doccenter-submission/agc-help-cert-faq-0000002329508280
fileName: agc-help-cert-faq-0000002329508280
lang: en
section: "Listing, Distribution & Ops > Release > AppGallery Connect (HarmonyOS 5 or Later) > Managing Certificates and Fingerprints"
updated: "2026-06-01 04:04:32"
---
# FAQs

#### Why does a certificate have a validity period? What is the impact of certificate expiration?

The validity period of a certificate is used to dynamically verify the validity of app sources. Currently, for a developer who has completed identity verification, the debug certificate is valid for one year, and the release certificate is valid for three years. For a developer who has not completed identity verification, the debug certificate is valid for 14 days.

Theoretically, certificate expiration does not affect apps that have been released. However, if a package signed by an expired certificate is uploaded for a version update, the update will fail. You are advised to replace the certificate in a timely manner.

#### Will an app fail to be updated after the release certificate is replaced?

The app update will not fail if the release certificate is replaced. However, the profile must be updated if the release certificate is replaced. If your app has integrated Huawei open capabilities (such as Account Kit), you need to configure the certificate fingerprint on the **Project settings** > **General information** page of AppGallery Connect after replacing the certificate. If you do not perform this operation, your app may fail to be authenticated by these open capabilities.

#### What can I do if the key file is lost? Will replacing the key file cause existing users to fail to update my app on AppGallery?

Keep the key file (.p12) and password secure. If lost, they cannot be retrieved. If the key file and password are lost, you can create a new key file (.p12) and CSR (.csr) file, generate a new certificate file (.cer) based on the new CSR file, and create a new profile (.p7b) based on the current app. Then existing users can update the app properly. If you create a new app, the app ID will change, which will affect the update of the app for existing users.

#### How do I check the validity period of a certificate? How can I replace a certificate?

- Checking the certificate validity period
  1. Sign in to AppGallery Connect and choose Certificates, app IDs, and profiles.
  2. In the navigation tree on the left, choose Certificates and view the certificate expiration date.
    AppGallery Connect will send you an email notification three months before the certificate expires.
    ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f7/v3/Yf7PG7P3QBqCWX0HP4nSxQ/en-us_image_0000002510141212.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=841A6122F91199DD28052B01B5C2B3DC3A170BA1FEE92C96629ACE9D4580CE97)
- Replacing a certificate
  1. Click Revoke to delete a certificate.
  2. Request a new release certificate and a new release profile.
  3. In DevEco Studio, configure new signing information to compile a new package.
  4. Release the new version through AppGallery Connect.

#### What can I do if the number of certificates reaches the upper limit?

Each type of certificate in AppGallery Connect has a quantity limit. When the number of certificates reaches the upper limit, you can use any of the following methods:

- Revoke redundant certificates of the corresponding type. Before revoking a certificate, ensure that it is not used by any app.
- If you have multiple apps, make these apps share one certificate. The following uses the release certificate as an example to describe how to share one release certificate among multiple apps:
  Assume that the certificate is occupied by an app named **myapp**, and the app information is as follows:
  - App package name: com.huawei.demo.myapp
  - Keystore file: myapp.p12
  - Certificate file name: myapp.cer
  - Profile name: myappRelease.p7b; associated certificate: myapp.cer
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/1f/v3/A4428FnCTA--kDlkUYTh3A/en-us_image_0000002363588865.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=9D073D3DDFAFF2F9E393AED8A46605916CF1AFEAA1D93C6BE410A8BEE37393AB)
  Configure signing information in DevEco Studio, as shown in the following figure.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/26/v3/4xhMDx66QNqWFhv7Ac0_5g/en-us_image_0000002329670352.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=45C38626506586773E206B049F246E103896F189BA404ADC016871E95E28EC33)
  To release a new app named **myservice**, you only need to request a new profile. When requesting a new profile, select the existing certificate as the associated certificate.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b1/v3/XlzE7WPASxGF8toM6lrQYg/en-us_image_0000002329670360.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=FD126837DA4AD3145E30021334FA72053DA1E4BDED996BF0A4FB5B973C42D018)
  The app information is as follows:
  - App package name: com.huawei.demo.hmservice
  - Keystore file: myapp.p12
  - Certificate file name: myapp.cer
  - Name of the new profile: myserviceRelease.p7b; associated certificate: myapp.cer
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/27/v3/k7JSUk1mQ5ixvBPanBDM4g/en-us_image_0000002329510540.png?HW-CC-KV=V1&HW-CC-Date=20261205T130656Z&HW-CC-Expire=31536000000&HW-CC-Sign=B8558B3D7F0904C8D53D97C4714DA95AC864DE8B6785CD8A95313FCBB896AB6F)
  In conclusion, if multiple apps need to be released, you can use the same certificate, but you need to request a new profile for each app. Other files can be reused.
