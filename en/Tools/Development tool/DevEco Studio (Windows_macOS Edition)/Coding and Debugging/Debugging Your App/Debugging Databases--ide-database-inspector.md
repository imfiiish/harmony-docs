---
title: "Debugging Databases"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-database-inspector
fileName: ide-database-inspector
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Debugging Your App"
updated: "2026-12-03 06:51:12"
---
# Debugging Databases

Since DevEco Studio 6.0.2 Beta1, the Database Inspector has been added, allowing you to execute SQL statements directly in DevEco Studio to view and modify your app database. This eliminates the need to export the database locally, improving development and debugging efficiency. It currently supports SQLite and vector databases.

You can also debug databases using the CLI. For detailed instructions, see [vector-store Database Debugging Tool Guide](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/vector-store-debug-tool) and [SQLite Debugging Tool](https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/sqlite-database-debug-tool).

#### When to Use

- When an app operation modifies the database content, you can check in real time whether the updated content meets expectations.
- You can modify data in the database in real time to construct test scenarios, improving testing efficiency.

#### Constraints

- The device system must be API version 22 or later. For systems earlier than API version 22, SQLite databases are view-only and cannot be modified, and vector databases are not supported.
- Apps signed with a release certificate are not supported.
- Only databases under the database directory can be debugged.
- Encrypted databases are not supported; use non-encrypted databases instead.
- Debugging private user or multi-user databases is not supported. Switch to the default user and use its corresponding database for debugging.
- Databases cannot be imported or exported.
- SQL execution constraints:
  - SQL execution does not support history logging.
  - SQL execution does not support transactions.
- Since version 26.0.0, the Database Inspector supports syntax highlighting and auto-completion hints for keywords, table names, and field names in SQLite databases.
- Since version 26.0.0, the SQL editor allows you to execute multiple SQL statements separated by semicolons (;), or right-click one or more SQL statements to execute them.

#### Procedure

1. Choose **View** > **Tool Windows** > **Database Inspector** from the menu bar to open the Database Inspector.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/5b/v3/EIY7C6H6RHa7C27SHXIVSw/en-us_image_0000002821742973.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=F95BBECC7E819508775461830F1D6E96094A94CAC9F1927744957C4F0FE9D2F8)
  The functions of each area on the **Database Inspector** page are as follows: ① device selection; ② app package name selection; ③ database and table information display; ④ SQL execution and data viewing.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/61/v3/GI0hD7yiSxu9tUOsTGhg-Q/en-us_image_0000002821742975.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=424889BBBD01420E24F854E08AC67713468363D4A4A41C44B1A84D7A3C36C28D)
2. Select a device (which must already be connected) from the drop-down list.
3. Select a package name and click **Connect to Databases** on the right to view the database information.
  Depending on the device's API version, the Database Inspector shows different database paths: for those earlier than API version 22, the database is downloaded to the local computer and its path is displayed; for API version 22 and later, the path shown is the one to the database on the device.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/b7/v3/pzPC21mnQZOi3heHSZmwcQ/en-us_image_0000002792863064.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=5CFAC3D6EA9DA69E73D609662D7A5ADA5C5792DBE92ADCE29E780B970181A2BE)
4. Double-click a database table name to display its data in the right pane, with a default of 20 entries per page.
  Since version 26.0.0, visual editing of table data is supported (limited to basic data types: strings, numbers, booleans, and more; binary data types are not supported). Double-click a cell, enter data, and press **Enter** or click another area to submit the changes.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/7/v3/roFJ8kUfQjimUTGBWxO4rw/en-us_image_0000002792863056.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=1B1996EECC8647CECCD9C855E31D1FE80B76E1A82D3918AC144EE4D75BD49CC8)
5. Click **New Query** on the left pane; an **SQL Editor** tab will appear on the right. Select the desired database, enter the SQL statement, and click **Execute** to view or modify data.
  After modifying data, click **Refresh Table** below the SQL input box to refresh the data on the page.
  - After data is modified via SQL statements or updated by the app, the data display page does not support automatic refreshing. You must re-execute the query statement or click the refresh button.
  - Modifications must be made via SQL statements; direct editing within the data view is not supported.
  ![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/88/v3/v-hCPy3MRGau2aW65ErOxg/en-us_image_0000002821822975.png?HW-CC-KV=V1&HW-CC-Date=20261205T130404Z&HW-CC-Expire=31536000000&HW-CC-Sign=D30CB2F16624336E35BD3DE56BBC42DE28A017601DC03871C0CC52155C38B56D)
