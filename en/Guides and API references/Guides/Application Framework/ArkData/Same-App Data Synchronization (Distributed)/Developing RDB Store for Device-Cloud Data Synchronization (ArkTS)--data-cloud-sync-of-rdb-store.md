---
title: "Developing RDB Store for Device-Cloud Data Synchronization (ArkTS)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/data-cloud-sync-of-rdb-store
fileName: data-cloud-sync-of-rdb-store
lang: en
section: "Guides and API references > Guides > Application Framework > ArkData > Same-App Data Synchronization (Distributed)"
updated: "2026-12-02 11:49:57"
---
# Developing RDB Store for Device-Cloud Data Synchronization (ArkTS)

#### Use Cases

Device-cloud data synchronization: RDB stores support device-cloud data synchronization, with the cloud serving as the central data node. Devices synchronize data with the cloud to maintain data consistency across devices logged in to the same account.

HarmonyOS 6.1.0 and later versions support device-cloud data synchronization using RDB stores.

#### Constraints

- A maximum of 16 RDB stores can be opened simultaneously for an application.
- Each database supports a maximum of eight callbacks for subscription of data change notifications.
- Databases whose security level is S4 cannot be synchronized to the cloud.
- The size of a single asset ranges from 1 byte to 50 GB.
- The primary key of the same table between devices must be unique (the auto-increment primary key cannot be used).
- When asset-related data is deleted, the device-cloud synchronization does not proactively delete local asset files. The application needs to manage the files.
- Columns in the device-cloud synchronization table can only be added, but cannot be modified or deleted. Otherwise, incompatibility issues may occur.
- RDB stores support the SQLite data type and SQLite constraints (the NOT NULL constraint does not need to be added).

#### API Description

The following table lists the APIs for using the RDB store to implement device-cloud data synchronization. For more APIs and their usage, see [@ohos.data.relationalStore (RDB Store)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-relationalstore) and [@ohos.data.cloudData (Device-Cloud Service)](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-data-clouddata).

| API | Description |
| --- | --- |
| getRdbStore(context: Context, config: StoreConfig): Promise<RdbStore> | Creates an RDB store based on the specified context and config. |
| setDistributedTables(tables: Array<string>, type?: DistributedType, config?: DistributedConfig): Promise<void> | Sets distributed database tables. |
| on(event: 'dataChange', type: SubscribeType, observer: Callback<Array<string>>\| Callback<Array<ChangeInfo>>): void | Subscribes to data changes of this RDB store. The registered callback will be invoked when data in a distributed or local RDB store changes. |
| off(event:'dataChange', type: SubscribeType, observer?: Callback<Array<string>>\| Callback<Array<ChangeInfo>>): void | Unsubscribes from data change events. |
| cloudSync(mode: SyncMode, tables: string[], progress: Callback<ProgressDetails>, callback: AsyncCallback<void>): void | Manually starts device-cloud sync of the specified table. |
| setCloudStrategy(strategy: StrategyType, param?: Array<commonType.ValueType>): Promise<void> | Sets the device-cloud sync strategy for the application. If no strategy is set, the global strategy set by setGlobalCloudStrategy is used. If the global strategy is not set, the application data is synced over Wi-Fi and the cellular network by default. |

#### How to Develop

Assume that data on device A changes and device B subscribes to data change notifications to implement device-cloud-device data synchronization.

1. Import the required module.
  ```
  import { relationalStore,cloudData } from '@kit.ArkData';
  ```
2. Create an RDB store on device A and set the device-cloud synchronization distributed table.
  ```
  import { BusinessError } from '@kit.BasicServicesKit';
  
  let store:relationalStore.RdbStore | undefined = undefined
  // Create an RDB store and set the device-cloud synchronization distributed table.
  const STORE_CONFIG: relationalStore.StoreConfig = {
    name: 'RdbTest.db', // Database file name.
    securityLevel: relationalStore.SecurityLevel.S1 // Database security level.
  };
  store = await relationalStore.getRdbStore(getContext(), STORE_CONFIG);
  try {
    if (store != undefined) {
      await store.executeSql('CREATE TABLE IF NOT EXISTS EMPLOYEE(employeeId TEXT PRIMARY KEY,NAME TEXT NOT NULL,AGE INTEGER,SALARY REAL NOT NULL,CODES BLOASSET ASSET)',
        null);
      await store.executeSql('CREATE TABLE IF NOT EXISTS SALARY(costId TEXT PRIMARY KEY,employeeId TEXT,SALARY REAL NOT NULL, performance_SALARY REAL, BONOUREAL)',
        null);
      // Set the distributed synchronization table. The table can be distributed between the device and the cloud.
      let config: relationalStore.DistributedConfig = {
        The value **true** indicates that both auto sync and manual sync are supported, and the value **false** indicates that only manual sync is supported.
      };
      // Set distributed database tables.
      store.setDistributedTables(["EMPLOYEE", "SALARY"], relationalStore.DistributedType.DISTRIBUTED_CLOUD, config);
      // Perform related operations.
    }
  } catch (err) {
    console.error(`executeSql or setDistributedTables failed,errcode:${JSON.stringify(err)}.`);
  }
  ```
3. Set the device-cloud synchronization policy on device B.
  ```
  try {
    // Set the network policy to allow only Wi-Fi network synchronization.
    await cloudData.setCloudStrategy(cloudData.StrategyType.NETWORK, [cloudData.NetWorkStrategy.WIFI]).then(() => {
      console.info(`setCloudStrategy success.`);
    }).catch((err: BusinessError) => {
      console.error(`setCloudStrategy failed,errcode:${JSON.stringify(err)}.`);
    });
  } catch (err) {
    console.error(`setCloudStrategy failed,errcode:${JSON.stringify(err)}.`);
  }
  ```
4. Sync data between the device and cloud.
  - If autoSync is set to true in step 2, device-cloud data auto-synchronization is enabled. The data change notification on the cloud may not be sent in a timely manner. If device B confirms that the data on device A changes, you can call the cloudSync () method to manually synchronize the data.
  - If autoSync is set to false in step 2, device-cloud data auto-synchronization is not supported. You can only manually perform device-cloud synchronization.
    ```
    try {
      if (store != undefined) {
        //Manually perform device-cloud synchronization of a specified table in SYNC_MODE_TIME_First mode, indicating that data is synchronized from the end with the latest modification time to the end with the latest modification time.
        const tables = ["table1", "table2"];
        store.cloudSync(relationalStore.SyncMode.SYNC_MODE_TIME_FIRST, tables, (ProgressDetails: relationalStore.ProgressDetails)=> {
          console.info("Progress:" + `\n` + JSON.stringify(ProgressDetails));
        }, (err: BusinessError) => {
          if (err) {
            console.error(`Cloud sync failed,code is ${err. code},message is ${err.message}`);
            return;
          }
          console.info(`Cloud sync success`);
        });
      }
    } catch (err) {
      console.error(`cloudSync failed,errcode:${JSON.stringify(err)}.`);
    }
    ```
5. Device B subscribes to the data change notification listener.
  Only subscribed devices can receive notifications. If the process is terminated or breaks down, the device cannot receive notifications. If you need to obtain data changes on the cloud during startup, you can use the cursor to query the data changes.
  ```
  let accountObserver = (accounts: Array<string>) => {
    for (let i = 0; i < accounts.length; i++) {
      console.info(`${accounts[i]} data changed`);
    }
  }
  
  try {
    // Subscribe to cloud data changes. The accountObserver function needs to be passed.
    if (store != undefined) {
      (store as relationalStore.RdbStore).on("dataChange", relationalStore.SubscribeType.SUBSCRIBE_TYPE_CLOUD, accountObserver);
    }
  } catch (err) {
    console.error(`Register observer failed,code is ${err.code},message is ${err.message}`);
  }
  
  try {
    // You can unsubscribe from the device-cloud data changes if required.
    if(store != undefined) {
      (store as relationalStore.RdbStore).off('dataChange', relationalStore.SubscribeType.SUBSCRIBE_TYPE_CLOUD, accountObserver);
    }
  } catch (err) {
    let code = (err as BusinessError).code;
    let message = (err as BusinessError).message
    console.error(`Unregister observer failed, code is ${code},message is ${message}`);
  }
  ```
6. After receiving the data change notification, device B can use the cursor to query data changes on the cloud.
  - You can use the cursor to query the changed data in the synchronization table. Data management binds a cursor field to each row of data. Each time a row of data is added, deleted, or modified, the value of the cursor field is the maximum value plus 1. The application uses predicates.greaterThan(relationalStore.Field.CURSOR_FIELD, currentCursor) to transfer the last maximum cursor. If the data is changed, the database returns a larger cursor.
  - The autoCleanDirtyData field must be set to false. Otherwise, the deleted data cannot be detected. After the autoCleanDirtyData field is set to false, the local data is not deleted when data is deleted from the cloud. The application can query the deleted data through the cursor. You need to call the cleanDirtyData method to delete the local data.
    ```
    const STORE_CONFIG: relationalStore.StoreConfig = {
      name: 'RdbTest.db',
      autoCleanDirtyData: false,
      securityLevel: relationalStore.SecurityLevel.S1
    };
    store = await relationalStore.getRdbStore(getContext(), STORE_CONFIG);
    // ...
    // The application needs to obtain the previously saved cursor: getCursor ()
    // Obtain the cursor that has been synchronized by the application last time. The application needs to make the cursor persistent.
    let currentCursor: number = 0; // Obtained cursor for the last synchronization.
    let predicates = new relationalStore.RdbPredicates("EMPLOYEE");
    predicates.greaterThan(relationalStore.Field.CURSOR_FIELD, currentCursor);
    predicates.and();
    // Obtain only the changed data on the cloud.
    predicates.equalTo(relationalStore.Field.ORIGIN_FIELD, relationalStore.Origin.CLOUD);
    predicates.orderByAsc(relationalStore.Field.CURSOR_FIELD);
    if (store == undefined) {
      return;
    }
    // uuid: primary key in the synchronization table.
    let resultSet: relationalStore.ResultSet = await store.query(predicates, ["uuid"]);
    if (!resultSet || !resultSet.goToFirstRow()) {
      return;
    }
    let cursor: number = 0;
    let deleteFlag: number = 0;
    do {
      cursor = resultSet.getLong(resultSet.getColumnIndex(relationalStore.Field.CURSOR_FIELD));
      deleteFlag = resultSet.getLong(resultSet.getColumnIndex(relationalStore.Field.DELETED_FLAG_FIELD));
      // Check whether the app has the device-cloud synchronization deletion operation.
      if (deleteFlag) {
        // Process the deletion logic.
      } else {
        // Process the non-deletion logic.
      }
    } while (resultSet.goToNextRow());
    // Clear dirty data.
    store.cleanDirtyData("EMPLOYEE", cursor);
    // Save the new cursor value for the next data synchronization update.
    // SaveCursor("EMPLOYEE", cursor)
    resultSet.close();
    ```
