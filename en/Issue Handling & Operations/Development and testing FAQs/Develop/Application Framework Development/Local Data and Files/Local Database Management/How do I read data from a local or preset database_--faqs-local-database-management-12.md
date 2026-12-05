---
title: "How do I read data from a local or preset database?"
source: https://developer.huawei.com/consumer/en/doc/doccenter-dev-faq/faqs-local-database-management-12
fileName: faqs-local-database-management-12
lang: en
section: "Issue Handling & Operations > Development and testing FAQs > Develop > Application Framework Development > Local Data and Files > Local Database Management"
updated: "2026-05-15 01:46:51"
---
# How do I read data from a local or preset database?

**Solution**

1. Use the APIs of Core File Kit to open the local database, read data, and write the data to the database file in the application's sandbox directory /data/app/el2/100/database/(*bundleName*)/entry/rdb/.
  ```
  import { fileIo } from '@kit.CoreFileKit';
  import { relationalStore } from '@kit.ArkData';
  import { common } from '@kit.AbilityKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  
  // Obtaining the Context in EntryAbility, save it to AppStorage, then use AppStorage to retrieve it in the utility class.
  let context = AppStorage.get('context') as UIContext;
  let UiAbilityContent = context.getHostContext() as common.UIAbilityContext;
  let RDBDirectory = UiAbilityContent.databaseDir;
  let resource = UiAbilityContent.resourceManager;
  
  function initDatabase() {
    // Create a database sandbox directory
    try {
      let dirPath = RDBDirectory + '/rdb';
      fileIo.mkdirSync(dirPath);
    } catch (error) {
      console.error(`mkdir rdbPath failed, error code: ${error.code}, message: ${error.message}.`);
    }
  
    // Set db name
    let dbName: string = 'Objective.db';
  
    // Read the db file in the rawfile directory
    try {
      let content = resource.getRawFileContentSync(dbName);
      let cFile = RDBDirectory + '/rdb/' + dbName;
      let cacheFile = fileIo.openSync(cFile, fileIo.OpenMode.READ_WRITE | fileIo.OpenMode.CREATE);
      fileIo.write(cacheFile.fd, content.buffer);
      fileIo.closeSync(cacheFile.fd);
    } catch (error) {
      console.error(`callback getRawFd failed, error code: ${error.code}, message: ${error.message}.`);
    }
  }
  ```
2. Use getRdbStore to obtain the .db file stored in the sandbox directory.
  ```
  async function getRDB(): Promise<relationalStore.RdbStore | undefined> {
    let result: relationalStore.RdbStore | undefined = undefined;
    const STORE_CONFIG: relationalStore.StoreConfig = {
      name: 'Objective.db',
      securityLevel: relationalStore.SecurityLevel.S1
    };
  
    await relationalStore.getRdbStore(UiAbilityContent, STORE_CONFIG).then((rdbStore: relationalStore.RdbStore) => {
      result = rdbStore;
      console.info('Get RdbStore successfully.');
    }).catch((err: BusinessError) => {
      console.error(`Get RdbStore failed, code is ${err.code}, message is ${err.message}`);
    });
    return result;
  }
  ```
