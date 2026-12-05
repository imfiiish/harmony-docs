---
title: "Adding an Object Type"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cloudfoundation-database-add-object
fileName: cloudfoundation-database-add-object
lang: en
section: "Guides and API references > Guides > Application Services > Cloud Foundation Kit > Cloud DB"
updated: "2026-12-02 11:48:28"
---
# Adding an Object Type

You need to create an object type in AppGallery Connect.

#### Prerequisites

You have [enabled Cloud DB](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cloudfoundation-enable-database).

#### Procedure

1. Sign in to [AppGallery Connect](https://developer.huawei.com/consumer/en/service/josp/agc/index.html) and click **Development and services**.
2. Click the project for which you want to create an object type.
3. Go to **Serverless** > **Cloud DB**.
4. Click **Add** on the **Object Type** tab page.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/c8/v3/KBLYPG1pRS6SKZUfnJhshQ/en-us_image_0000002828670177.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=F1AE05B8660BCA8818FA27980770682F31497EC82919D0E8C6B8EAC0EDB0DEC9)
5. Set **Object Type Name** to **BookInfo**, and click **Next**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/fc/v3/xxUB2qjPQYO4HSXMWHacwA/en-us_image_0000002800270286.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=C6ED81B944436A1AA21A11779C55CEB6E7DE9BE1E030CE632C6742B1BAE8449E)
6. Click **+Add Field** to add the following fields, and click **Next**.
  | Field | Type | Primary Key | Not Null | Encrypt | Default Value |
  | --- | --- | --- | --- | --- | --- |
  | id | Integer | ✓ | ✓ | – | – |
  | bookName | String | – | ✓ | – | – |
  | author | String | – | – | – | – |
  | price | Double | – | – | – | – |
  | borrowerId | Integer | – | – | – | – |
  | borrowerName | String | – | – | – | – |
  | borrowerTime | Date | – | – | – | – |
7. Click the plus sign (+) to add an index named **bookName**, and click **Next**.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5a/v3/kFzlq3gcQ3i7zc8r0_hzLg/en-us_image_0000002800110354.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=5810F565419A79DC49506F9ECD120C89E96911DD4C32E75DFD8612BEE096D5A5)
8. Set role permissions and click **OK**.
  | Role | query | upsert | delete | Description |
  | --- | --- | --- | --- | --- |
  | Everyone | ✓ | ✓ | ✓ | All users, including authenticated and non-authenticated users. This role has the query permission by default and can be granted the upsert and delete permissions. For example, if the upsert permission is selected for this role, this role can write data to the object type. However, you are not advised to grant the upsert and delete permissions to the **Everyone** role. If **Encrypt** is selected for fields that belong to the object type, the full-process encryption function is enabled. In this case, the **Everyone** role does not have the query, upsert, and delete permissions, and the role permissions cannot be modified. |
  | Authenticated user | ✓ | ✓ | ✓ | Users who have passed the AppGallery Connect sign-in authentication. This role has the query permission by default and can be granted the upsert and delete permissions. For example, if the upsert permission is selected for this role, this role can write data to the object type. If **Encrypt** is selected for fields that belong to the object type, the full-process encryption function is enabled. In this case, the **Authenticated user** role does not have the query, upsert, and delete permissions, and the role permissions cannot be modified. |
  | Data creator | ✓ | ✓ | ✓ | Authenticated users who create data. This role has all permissions by default and can customize the permissions. For example, if the upsert permission is selected for this role, this role can write data to the object type. Each data record has a corresponding creator (namely an app user). Data creators can upsert or delete the data created only by themselves. The information about data creators is stored in the system table of data records. |
  | Administrator | ✓ | ✓ | ✓ | App developers who access Cloud DB through AppGallery Connect or Function as a Service (FaaS). This role has all permissions by default and can customize the permissions. For example, if the upsert permission is selected for this role, this role can write data to the object type. An administrator can manage and configure the permissions of other roles. |
9. View the created object type in the object type list.
10. Select the created object type **BookInfo** and click **Export**. If no object type is selected, all object types will be exported by default.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/42/v3/b1aF1e3sRDaLZEAuaZOVYw/en-us_image_0000002828550249.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=092EBC7C70A510A5BA9C4B47AC176AE67BA4A5722E4D5F84B71F685E6EC3E934)
11. Set the file format to **JSON** and click **OK**. This file will be used when you [import an object type file](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/cloudfoundation-database-add-file).
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/a9/v3/VI_JWz3_Toynda7Fi1U3WQ/en-us_image_0000002828670179.png?HW-CC-KV=V1&HW-CC-Date=20261205T130457Z&HW-CC-Expire=31536000000&HW-CC-Sign=DEE72E876C5BABEED0ABD7F3DC418B9074A5D4B6673664FEE414F10DEBB53443)
