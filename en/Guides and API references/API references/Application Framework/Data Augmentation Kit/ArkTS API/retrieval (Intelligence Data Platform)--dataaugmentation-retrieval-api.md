---
title: "retrieval (Intelligence Data Platform)"
source: https://developer.huawei.com/consumer/en/doc/doccenter-references/api/dataaugmentation-retrieval-api
fileName: dataaugmentation-retrieval-api
lang: en
section: "Guides and API references > API references > Application Framework > Data Augmentation Kit > ArkTS API"
updated: "2026-12-02 11:55:32"
---
# retrieval (Intelligence Data Platform)

The ArkData Intelligence Platform (AIP) provides on-device data intelligence capabilities, enabling AI-powered data processing on devices. To underpin AI-powered processing on devices, the AIP supports the following capabilities:

- Multimodal embedding model: leverages embedding models to generate vector representations for multimodal data, mapping text, images, and other data into a unified vector space for semantic-based multimodal knowledge retrieval.
- Multimodal data storage: supports on-device storage for vectors, inverted indexes, and other multimodal data, eliminating the need to send raw data to the server for processing. This reduces the risk of data leakage.
- Knowledge retrieval: enables semantic-based retrieval of user knowledge based on functions such as semantic indexing, knowledge graphs, recall, and re-ranking.
- Knowledge generation and collation: implements efficient data organization and knowledge generation based on user data such as user documents, messages, emails, photos, videos, calendar events, and screen context, enabling the transformation of data into knowledge.

**Since:** 6.0.0(20)

#### Modules to Import

```
import { retrieval } from '@kit.DataAugmentationKit';
```

#### getRetriever

getRetriever(config: RetrievalConfig): Promise<Retriever>

Obtains the retriever to perform multi-channel retrieval and recall. This API uses a promise to return the result.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

**Parameters:**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| config | [RetrievalConfig](#retrievalconfig) | Yes | Retriever configuration information. This parameter is used to configure the behavior of the retriever, including the configuration information array of different retrieval channels. The **channelConfigs** field is mandatory and indicates the array of configuration information about different retrieval channels. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<[Retriever](#retriever)> | Promise used to return the retriever object. |

**Example:**

```
import { retrieval } from '@kit.DataAugmentationKit';
import { relationalStore } from '@kit.ArkData';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct Page {
  async retrieve() {
    let vectorDBConfig:retrieval.DbConfig = {
      name:"vector_store_test.db",
      securityLevel:relationalStore.SecurityLevel.S3
    }

    let invidxDBConfig:retrieval.DbConfig = {
      name:"invidx_store_test.db",
      securityLevel:relationalStore.SecurityLevel.S3
    }
    let context: Context | undefined = this.getUIContext().getHostContext();
    if (context == undefined) {
      console.info("getHostContext failed.");
      return;
    }
    let channelConfigVector:retrieval.ChannelConfig = {
      channelType:retrieval.ChannelType.VECTOR_DATABASE,
      context:context,
      dbConfig:vectorDBConfig
    }

    let channelConfigInvIdx:retrieval.ChannelConfig = {
      channelType:retrieval.ChannelType.INVERTED_INDEX_DATABASE,
      context:context,
      dbConfig:invidxDBConfig
    }

    let retrievalConfig:retrieval.RetrievalConfig = {
      channelConfigs:[channelConfigInvIdx, channelConfigVector]
    }

    let globalRetriever:retrieval.Retriever | undefined;
    // Obtain the retriever.
    await retrieval.getRetriever(retrievalConfig)
      .then((retriever:retrieval.Retriever) => {
        globalRetriever = retriever;
        console.info("globalRetriever is success");
      })
      .catch((err:BusinessError) => {
        globalRetriever = undefined;
        console.error("Failed to get Retriever and code is " + err.code);
      })
  }

  build() {
    Column() {
      Text('test')
    }
  }
}
```

#### RetrievalConfig

Manages recall configurations.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| channelConfigs | Array<[ChannelConfig](#channelconfig)> | Yes | Array of configuration information of different retrieval channels. |

#### ChannelConfig

Manages the configuration information of each retrieval channel.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| channelType | [ChannelType](#channeltype) | No | No | Database type of the current retrieval channel. |
| context | [common.BaseContext](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-inner-application-basecontext) | No | No | App context. App context of the FA model. App context of the stage model. |
| dbConfig | [DbConfig](#dbconfig) | No | No | Database configuration of the current retrieval channel. |

#### ChannelType

Describes enumerated values of the database type.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

| Name | Value | Description |
| --- | --- | --- |
| VECTOR_DATABASE | 0 | Vector database. |
| INVERTED_INDEX_DATABASE | 1 | Inverted index database. |

#### DbConfig

type DbConfig = relationalStore.StoreConfig

Describes database configurations.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

| Type | Description |
| --- | --- |
| [relationalStore.StoreConfig](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-data-relationalstore-i#storeconfig) | Database configurations. |

#### Retriever

Performs multi-channel retrieval and recall.

Before calling any of the following APIs, you must obtain a retriever instance by using [retrieval.getRetriever](#getretriever).

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

#### retrieveRdb

retrieveRdb(query: string, condition: RetrievalCondition): Promise<RdbRecords>

Retrieves data that meets the retrieval conditions (including the query word segmentation and recall conditions) from a relational database (RDB). This API uses a promise to return the result asynchronously.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

**Parameters:**

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| query | string | Yes | Query keyword for the current retrieval. The value contains a maximum of 1000 bytes. |
| condition | [RetrievalCondition](#retrievalcondition) | Yes | Retrieval condition. |

**Returns:**

| Type | Description |
| --- | --- |
| Promise<[RdbRecords](#rdbrecords)> | Promise used to return the retrieval results. |

**Error codes:**

For details about the error codes, please refer to [ArkTS API Error Codes](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-dataaugmentation).

| ID | Error Message |
| --- | --- |
| [1021200001](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-dataaugmentation#section1021200001-database-file-corrupted) | The database is corrupted. |
| [1021200002](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-dataaugmentation#section1021200002-database-or-transaction-closed) | The database is closed. |
| [1021200003](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-dataaugmentation#section1021200003-database-busy) | The database is busy. |
| [1021200004](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-dataaugmentation#section1021200004-insufficient-database-memory) | The database is out of memory. |
| [1021200100](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-dataaugmentation#section1021200100-sqlite-generic-error) | SQLite: Generic error. |
| [1021200101](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-dataaugmentation#section1021200101-sqlite-access-denied) | SQLite: Access permission denied. |
| [1021200102](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-dataaugmentation#section1021200102-sqlite-database-file-locked) | SQLite: The database file is locked. |
| [1021200103](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-dataaugmentation#section1021200103-sqlite-io-error) | SQLite: Some kind of disk I/O error occurred. |
| [1021200104](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-dataaugmentation#section1021200104-wal-file-size-exceeds-the-default-limit) | SQLite: The WAL file size exceeds the default limit. |
| [1021200105](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-dataaugmentation#section1021200105-unable-to-open-the-database-file) | SQLite: Unable to open the database file. |
| [1021201000](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-dataaugmentation#section1021201000-retrieval-recall-error) | Retrieval: An error occurred during the reacall phase. |
| [1021201001](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-dataaugmentation#section1021201001-retrieval-re-ranking-error) | Retrieval: An error occurred during the re-ranking phase. |
| [1021201002](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-dataaugmentation#section1021201002-retrieval-numerical-parameter-out-of-range) | Retrieval: The value of the numerical parameter is outside the constrained range. |
| [1021201003](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-dataaugmentation#section1021201003-retrieval-invalid-primary-keys) | Retrieval: There are invalid primary keys. |
| [1021201004](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-dataaugmentation#section1021201004-retrieval-unsupport-composite-primary-key-in-re-ranking) | Retrieval: A re-ranking algorithm that does not support composite primary keys was used. |
| [1021201005](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-dataaugmentation#section1021201005-retrieval-empty-string-field) | Retrieval: There are fields with empty strings. |
| [1021201006](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-dataaugmentation#section1021201006-retrieval-illegal-filter-input) | Retrieval: The filter input is invalid. |
| [1021201007](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-dataaugmentation#section1021201007-retrieval-invalid-recall-field-name) | Retrieval: There are invalid recall names in RecallCondition. |
| [1021201008](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-dataaugmentation#section1021201008-retrieval-vector-similarity-threshold-too-high) | Retrieval: The vector similarity threshold in VectorQuery is higher than the tiered threshold in VectorRerankParameter. |
| [1021201009](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-dataaugmentation#section1021201009-retrieval-rerankmethod-parameters-do-not-match-the-channel-type) | Retrieval: RerankMethod parameters do not match the channel type. |
| [1021201010](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-dataaugmentation#section1021201010-retrieval-empty-parameter-value) | Retrieval: There exists a parameter value that should not be empty but is actually empty |
| [1021200012](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/errorcode-dataaugmentation#section1021200012-unable-to-generate-embeddings) | Unable to generate embeddings. |

**Example:**

```
import { retrieval } from '@kit.DataAugmentationKit';
import { relationalStore } from '@kit.ArkData';
import { BusinessError } from '@kit.BasicServicesKit';

@Entry
@Component
struct Page {
 
async retrieve() {
    let vectorDBConfig:retrieval.DbConfig = {
      name:"vector_test.db",
      securityLevel:relationalStore.SecurityLevel.S3
    }

    let invidxDBConfig:retrieval.DbConfig = {
      name:"files_test.db",
      securityLevel:relationalStore.SecurityLevel.S3
    }
    let context: Context | undefined = this.getUIContext().getHostContext();
    if (context == undefined) {
      console.info("getHostContext failed.");
      return;
    }
    let channelConfigVector:retrieval.ChannelConfig = {
      channelType:retrieval.ChannelType.VECTOR_DATABASE,
      context:context,
      dbConfig:vectorDBConfig
    }

    let channelConfigInvIdx:retrieval.ChannelConfig = {
      channelType:retrieval.ChannelType.INVERTED_INDEX_DATABASE,
      context:context,
      dbConfig:invidxDBConfig
    }

    let retrievalConfig:retrieval.RetrievalConfig = {
      channelConfigs:[channelConfigInvIdx, channelConfigVector]
    }

    let globalRetriever:retrieval.Retriever | undefined;
    await retrieval.getRetriever(retrievalConfig)
      .then((retriever:retrieval.Retriever) => {
        globalRetriever = retriever;
        console.info("globalRetriever is success");
      })
      .catch((err:BusinessError) => {
        globalRetriever = undefined;
        console.error("Failed to get Retriever and code is " + err.code);
      })

    let fieldWeight:Record<string, number> = {
      "filename":4.0
    }

    let fieldSlops:Record<string, number> = {
      "filename":5
    }

    let bm25Strategy:retrieval.Bm25Strategy = {
      bm25Weight:1.5,
      columnWeight:fieldWeight
    }

    let exactStrategy:retrieval.ExactMatchingStrategy = {
      exactMatchingWeight:1.2,
      columnWeight:fieldWeight
    }

    let outOfOrderStrategy:retrieval.ProximityStrategy = {
      proximityWeight:1.0,
      columnWeight:fieldWeight,
      columnSlops:fieldSlops
    }

    let invertedIndexStrategies:Array<retrieval.InvertedIndexStrategy> = [bm25Strategy, exactStrategy, outOfOrderStrategy]

    let recallConditionInvIdx:retrieval.InvertedIndexRecallCondition ={
      ftsTableName:"files",
      primaryKey:["fileid"],
      fromClause:"files",
      responseColumns:["fileid", "filename", "keywords"],
      deepSize:2,
      invertedIndexStrategies:invertedIndexStrategies,
      recallName:"invIdxRecall"
    }

    // floatArray is the representation vector of the input query. You can modify it as required. It can be generated by the vectorization API or provided by the developer.
    let floatArray = new Float32Array([0.006954, -0.079041, 0.046173, 0.157959, -0.017212, 0.037018, -0.072083, -0.028488, -0.099854, 0.044037, -0.008911, -0.063049, 0.035950, -0.105835, 0.057739, 0.060364, -0.062042, 0.044159, 0.143188, 0.123901, -0.069641, -0.061920, -0.086731, -0.092468, 0.092957, -0.027649, -0.005497, -0.039276, 0.017502, -0.046570, -0.115906, 0.081177, -0.153931, -0.040588, 0.123474, -0.099060, 0.062042, 0.026352, -0.041382, -0.099548, 0.071167, -0.120850, 0.082642, 0.026398, -0.035614, -0.008545, -0.076660, -0.031067, 0.192017, -0.052582, 0.005310, 0.052734, 0.199463, 0.075195, -0.070740, -0.035950, 0.073120, 0.089172, 0.075989, 0.003582, 0.050201, -0.012787, 0.016647, -0.053619, 0.001906, -0.060181, -0.068359, -0.114502, -0.045013, 0.004547, -0.004673, -0.148071, 0.126343, 0.019394, -0.063110, -0.055908, 0.071228, 0.002369, 0.041412, 0.126709, -0.053467, 0.127808, 0.055420, 0.206177, 0.002169, -0.001452, 0.095520, -0.042511, 0.099243, -0.164185, 0.093384, -0.014618, -0.129150, -0.238770, -0.085327, 0.051300, -0.020004, 0.010063, -0.084351, -0.003567, 0.064941, -0.205322, -0.158936, -0.074768, 0.104370, 0.197021, -0.080688, -0.066772, -0.036346, 0.034912, -0.019760, 0.110474, 0.128662, 0.094727, 0.024948, -0.033356, -0.081848, 0.054474, -0.065857, -0.156494, 0.002527, 0.097595, -0.027420, 0.039185, 0.063965, 0.220093, 0.029556, -0.115417]);

    let vectorQuery:retrieval.VectorQuery = {
      column:"keywords",
      value:floatArray,
      similarityThreshold:0.35
    }

    let recallConditionVector:retrieval.VectorRecallCondition = {
      vectorQuery:vectorQuery,
      fromClause:"vector",
      primaryKey:["fileid"],
      responseColumns:["filename_text", "filename", "int64_value", "double_value", "bool_value", "blob_value"],
      recallName:"vectorRecall",
      deepSize:2
    }

    let vectorWeights:Record<string, number> = {
      "vectorRecall":0.5
    }

    let invidxWeights:Record<string, number> = {
      "invIdxRecall":0.5
    }

    let vectorRerankParameter:retrieval.VectorRerankParameter = {
      vectorWeights:vectorWeights,
      thresholds:[0.55, 0.45]
    }

    let invidxRerankParameter:retrieval.InvertedIndexRerankParameter = {
      invertedIndexWeights:invidxWeights,
    }

    let parameters:Record<retrieval.ChannelType, retrieval.RerankParameter> = {
      0:vectorRerankParameter,
      1:invidxRerankParameter
    }

    let rerankMethod:retrieval.RerankMethod = {
      rerankType:retrieval.RerankType.RRF,
      parameters:parameters,
      isSoftmaxNormalized:true
    }

    let groundTruthIds: Array<string> = ['1','2', '3'];
    let explain : retrieval.ExplanationConfig ={
      groundTruths: groundTruthIds
    }

    let retrievalCondition:retrieval.RetrievalCondition = {
      rerankMethod:rerankMethod,
      recallConditions:[recallConditionInvIdx, recallConditionVector],
      resultCount:2,
      explanation:explain
    }

    if (globalRetriever != undefined) {
      let query:string = "Sports Live";
      // Perform retrieval.
      globalRetriever.retrieveRdb(query, retrievalCondition)
        .then((rdbdata:retrieval.RdbRecords) => {

          console.info(`#########  retrieval result ############`);
          for (let i = 0; i < rdbdata.records.length; i++) {
            console.info(` primaryKey is ${rdbdata.records[i].primaryKey}`);
            Object.keys(rdbdata.records[i].columns).forEach((key) => {
              if (rdbdata.records && rdbdata.records[i]) {
                let value = rdbdata.records[i].columns[key];
                console.info(`recall Scores Key: ${key}, Value: ${value}`);
              }
            });
            console.info(`score is ${rdbdata.records[i].score}`);

            Object.keys(rdbdata.records[i].recallScores).forEach((channelType) => {
              if (rdbdata.records) {
                let scores:Record<string, retrieval.RecallScore>  = rdbdata.records[i].recallScores[channelType];
                Object.keys(scores).forEach((key)=>{
                  let value = scores[key];
                  console.info(`recall Scores channelType is ${channelType}, Key: ${key}, score: ${value.score}`);
                });
              }
            });
            console.info("recall Scores", rdbdata.records[i].recallScores.toString());
            Object.keys(rdbdata.records[i].features).forEach((key) => {
              if (rdbdata.records && rdbdata.records[i]) {
                let value = rdbdata.records[i].features[key];
                console.info(`features Key: ${key}, Value: ${value}`);
              }
            });
            console.info(`similarityLevel is ${rdbdata.records[i].similarityLevel}`);

          }

          console.info(`#########  missdGroundTruthsPrimaryKey ############`);
          if(rdbdata.missedGroundTruths != undefined && rdbdata.missedGroundTruths.length != 0){
            for (let i = 0; i < rdbdata.missedGroundTruths.length; i++) {
              console.info(`missdGroundTruthsPrimaryKey is ${rdbdata.missedGroundTruths[i].primaryKey}`);
              Object.keys(rdbdata.missedGroundTruths[i].columns).forEach((key) => {
                if (rdbdata.missedGroundTruths && rdbdata.missedGroundTruths[i]) {
                  let value = rdbdata.missedGroundTruths[i].columns[key];
                  console.info(`missdGroundTruths recall Scores Key: ${key}, Value: ${value}`);
                }
              });
              console.info(` missdGroundTruths score is ${rdbdata.missedGroundTruths[i].score}`);

              Object.keys(rdbdata.missedGroundTruths[i].recallScores).forEach((channelType) => {
                if (rdbdata.missedGroundTruths) {
                  let scores:Record<string, retrieval.RecallScore>  = rdbdata.missedGroundTruths[i].recallScores[channelType];
                  Object.keys(scores).forEach((key)=>{
                    let value = scores[key];
                    console.info(`missdGroundTruths recall Scores channelType is ${channelType}, Key: ${key}, score: ${value.score}`);
                  });
                }
              });
              console.info("missdGroundTruths recall Scores", rdbdata.missedGroundTruths[i].recallScores.toString());
              Object.keys(rdbdata.missedGroundTruths[i].features).forEach((key) => {
                if (rdbdata.missedGroundTruths && rdbdata.missedGroundTruths[i]) {
                  let value = rdbdata.missedGroundTruths[i].features[key];
                  console.info(`missdGroundTruths features Key: ${key}, Value: ${value}`);
                }
              });
              console.info(`missdGroundTruths similarityLevel is ${rdbdata.missedGroundTruths[i].similarityLevel}`);
            }
          }
          console.info("retrieval success.");
        })
        .catch((err:BusinessError) => {
          console.error("Failure in retrieveRdb and code is " + err.code);
        })
    }
  }

  build() {
    Column() {
      Text('test')
    }
  }
}
```

#### RetrievalCondition

Retrieval condition.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| recallConditions | Array<[RecallCondition](#recallcondition)> | No | No | Recall conditions. Each element in the array corresponds to a recall operation. |
| rerankMethod | [RerankMethod](#rerankmethod) | No | Yes | Re-ranking method. The default value of **rerankType** is the RRF algorithm, and the value of **parameters** follows the retrieval channel settings in [RecallCondition](#recallcondition). |
| resultCount | number | No | Yes | Maximum number of results that can be returned after re-ranking. The default value is **500**. The value must be a positive integer greater than or equal to 1. |
| explanation | [ExplanationConfig](#explanationconfig) | No | Yes | Retrieval explanation. |

#### ExplanationConfig

Defines retrieval explanation configurations.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| groundTruths | Array<string> | No | No | ID of the document to be explained. The value is a random character string. |

#### RecallCondition

type RecallCondition = InvertedIndexRecallCondition | VectorRecallCondition

Defines recall conditions.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

| Type | Description |
| --- | --- |
| [InvertedIndexRecallCondition](#invertedindexrecallcondition) | Inverted index recall conditions. |
| [VectorRecallCondition](#vectorrecallcondition) | Vector recall conditions. |

#### InvertedIndexRecallCondition

Defines inverted index recall conditions.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| ftsTableName | string | No | No | Name of the full-text search (FTS) data table used for inverted index retrieval, which is used as the input for executing the BM25 function. The value must be an existing table name and cannot be an empty string. |
| fromClause | string | No | No | Name of the query target index. The value cannot be an empty string. The table specified by **fromClause** contains all fields involved in **filters**. Two types of values are allowed for these fields: 1. The same value as that of **ftsTableName**. In this case, the inverted index retrieval is performed only in the inverted index table. 2. A value in a complete format of a **select...join** statement to connect the element table other than the FTS table as the retrieval table. (In this case, the **select** statement must contain the **rowid** field, and this field must be from the FTS table. For example, if **ftsTableName** is **files** and the element table metadata needs to be filtered, **fromClause** must be defined as follows: **"SELECT files.rowid as rowid, * FROM metadata JOIN files ON metadata.fileid = files.fileid"**.) |
| primaryKey | Array<[ColumnName](#columnname)> | No | No | Primary key field of the recall result, which is used as one of the recall fields for aggregating the documents recalled in multiple channels. The number of primary key fields for each recall operation in a query must be the same and the fields cannot be empty. |
| responseColumns | Array<[ColumnName](#columnname)> | No | No | Set of fields that need to be recalled additionally. In Array<[ColumnName](#columnname)&gt, [ColumnName](#columnname) cannot be empty. |
| invertedIndexStrategies | Array<[InvertedIndexStrategy](#invertedindexstrategy)> | No | Yes | Recall strategy list, which determines how the inverted index table is scored. If this parameter is left empty, full table matching is performed by default. |
| recallName | [RecallName](#recallname) | No | Yes | Name of the current retrieval channel, which is used to identify the re-ranking phase. The default value is a random character string. This parameter can be left unspecified in the constructor. If this parameter is specified, the value cannot be an empty string. |
| filters | Array<[FilterInfo](#filterinfo)> | No | Yes | Additional filter conditions. |
| deepSize | number | No | Yes | Maximum number of results that can be returned in the current recall process in the re-ranking phase. The default value is **500**. The value must be a positive integer. |

#### ColumnName

type ColumnName = string

Defines column names in data tables. The value type is string.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

| Type | Description |
| --- | --- |
| string | Type of the column name of the data table. The value is a random character string. |

#### RecallName

type RecallName = string

Defines the name of an inverted index recall channel or a vector recall channel, which is a character string. If two vector recall channels are available, name both of them for differentiation.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

| Type | Description |
| --- | --- |
| string | Type of a recall channel name, which is a random character string. |

#### FilterInfo

Defines filter information.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| columns | Array<[ColumnName](#columnname)> | No | No | Name of the column to be filtered. |
| operator | [Operator](#operator) | No | Yes | Defines the operator in a filter condition. The filtering function takes effect only when **operator** and at least one of the **filterValue** and **filterRange** parameters are set. |
| filterValue | [FilterValue](#filtervalue) | No | Yes | Value in the filter condition. |
| filterRange | [FilterRange](#filterrange) | No | Yes | Range in the filter condition. |

#### FilterValue

type FilterValue = string | number | bigint

Value in the filter condition.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

| Type | Description |
| --- | --- |
| string | If the received value of **FilterValue** is of the string type, the filter condition is of the string type. |
| number | If the received value of **FilterValue** is of the number type, the filter condition is of the number type. |
| bigint | If the received value of **FilterValue** is of the bigint type, the filter condition is of the int64 type. |

#### FilterRange

Defines the value range in a filter condition.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

| Name | Type | Mandatory | Description |
| --- | --- | --- | --- |
| max | number | Yes | Maximum filter value. |
| min | number | Yes | Minimum filter value. The value must be less than the maximum filter value. |

#### Operator

Defines the operator in a filter condition. The **column** parameter indicates the field name in the database table, and **filterValue** indicates the field value.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

| Name | Value | Description |
| --- | --- | --- |
| OP_EQ | '=' | Checks whether the value of **<column>** is equal to that of **<filterValue>**. |
| OP_NE | '!=' | Checks whether the value of **<column>** is not equal to that of **<filterValue>**. |
| OP_LT | '<' | Checks whether the value of **<column>** is less than that of **<filterValue>** (a number). |
| OP_LE | '<=' | Checks whether the value of **<column>** is less than or equal to that of **<filterValue>** (a number). |
| OP_GT | '>' | Checks whether the value of **<column>** is greater than that of **<filterValue>** (a number). |
| OP_GE | '>=' | Checks whether the value of **<column>** is greater than or equal to that of **<filterValue>** (a number). |
| OP_IN | 'IN' | Checks whether the value of **<column>** is contained in **<filterValue>**. The **<filterValue>** parameter is a string, in which values are separated by commas (,). |
| OP_NOT_IN | 'NOT_IN' | Checks whether the value of **<column>** is not contained in **<filterValue>**. The **<filterValue>** parameter is a string, in which values are separated by commas (,). |
| OP_BETWEEN | 'BETWEEN' | Checks whether the value of **<column>** is between **<filterRange.min>** and **<filterRange.max>**. |
| OP_LIKE | 'LIKE' | Matches **<column>** that contains **<filterValue>** through **LIKE**, in which **<filterValue>** is a string. |
| OP_NOT_LIKE | 'NOT_LIKE' | Matches **<column>** that does not contain **<filterValue>** through **NOT LIKE**, in which **<filterValue>** is a string. |

#### InvertedIndexStrategy

type InvertedIndexStrategy = Bm25Strategy | ExactMatchingStrategy | ProximityStrategy

Defines the inverted index recall strategies.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

| Type | Description |
| --- | --- |
| [Bm25Strategy](#bm25strategy) | BM25 strategy. A search target can be recalled as long as it matches 80% of the core terms in the query. The recalled results are scored based on the BM25 algorithm. This strategy is suitable for scenarios with relatively lenient requirements for search target matching. |
| [ExactMatchingStrategy](#exactmatchingstrategy) | Exact match strategy. A search target can only be recalled if it exactly matches the query terms. This strategy is suitable for scenarios with strict requirements for search target matching. |
| [ProximityStrategy](#proximitystrategy) | Unordered match strategy. The word segmentation results of the query terms do not need to appear in the search target in the original order. A search target can be recalled as long as all word segmentation results appear within a specified proximity window. This strategy is suitable for scenarios with medium requirements for search target matching. |

#### Bm25Strategy

Defines the BM25 strategy used for inverted index retrieval.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| bm25Weight | number | No | No | Scoring weight of the BM25 strategy, which controls the impact of the strategy on the final ranking of recalled results when multiple inverted index strategies are applied simultaneously. |
| columnWeight | Record<[ColumnName](#columnname), number> | No | Yes | Fields (**ColumnName**) that the strategy applies to and weight (**number**) of each field. The weight is used to control the impact of field matching on the final result. If **ColumnName** is left empty, the strategy applies to all fields in the inverted index table by default, and a field named the inverted index table is added, with the weight value (**number**) being **1.0**. If **ColumnName** is not empty (namely, the value is not an empty string), the weight value is a non-negative number. |

#### ExactMatchingStrategy

Defines the exact match strategy used for inverted index retrieval.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| exactMatchingWeight | number | No | No | Scoring weight of the exact match strategy, which controls the impact of the strategy on the final ranking of recalled results when multiple inverted index strategies are applied simultaneously. |
| columnWeight | Record<[ColumnName](#columnname), number> | No | Yes | Fields (**ColumnName**) that the strategy applies to and weight (**number**) of each field. The weight is used to control the impact of field matching on the final result. If **ColumnName** is left empty, the strategy applies to all fields in the inverted index table by default, and a field named the inverted index table is added, with the weight value (**number**) being **1.0**. If **ColumnName** is not empty (namely, the value is not an empty string), the weight value is a non-negative number. |

#### ProximityStrategy

Defines the approximate and unordered match strategy used for inverted index retrieval.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| proximityWeight | number | No | No | Scoring weight of the approximate and unordered match strategy, which controls the impact of the strategy on the final ranking of recalled results when multiple inverted index strategies are applied simultaneously. |
| columnWeight | Record<[ColumnName](#columnname), number> | No | Yes | Fields (**ColumnName**) that the strategy applies to and weight (**number**) of each field. The weight is used to control the impact of field matching on the final result. If **ColumnName** is left empty, the strategy applies to all fields in the inverted index table by default, and a field named the inverted index table is added, with the weight value (**number**) being **1.0**. If **ColumnName** is not empty (namely, the value is not an empty string), the weight value is a non-negative number. |
| columnSlops | Record<[ColumnName](#columnname), number> | No | Yes | Offset configuration used by each field. For fields whose default values are the same as that of **columnWeight**, the value is 10. The field cannot be empty, and the value must be a non-negative number. |

#### VectorRecallCondition

Defines vector recall conditions.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| vectorQuery | [VectorQuery](#vectorquery) | No | No | Query term vector used for vector retrieval. |
| fromClause | string | No | No | Name of the query target index. The value cannot be an empty string. The table specified by **fromClause** contains all fields involved in **filters**. Two types of values are allowed for these fields: 1. The same value as that of **ftsTableName**. In this case, the inverted index retrieval is performed only in the inverted index table. 2. A value in a complete format of a **select...join** statement to connect the element table other than the FTS table as the inverted index retrieval table. (In this case, the **select** statement must contain the **rowid** field, and this field must be from the FTS table. For example, if **ftsTableName** is **files** and the element table metadata needs to be filtered, **fromClause** must be defined as follows: **"SELECT files.rowid as rowid, * FROM metadata JOIN files ON metadata.fileid = files.fileid"**) . |
| primaryKey | Array<[ColumnName](#columnname)> | No | No | Primary key field of the recall result, which is used as one of the recall fields for aggregating the documents recalled in multiple channels. The number of primary key fields for each **RecallCondition** in a query must be the same and the fields cannot be empty. |
| responseColumns | Array<[ColumnName](#columnname)> | No | No | Set of fields that need to be recalled additionally. The value of **ColumnName** cannot be empty. |
| recallName | [RecallName](#recallname) | No | Yes | Name of the current retrieval channel, which is used to identify the re-ranking phase. The default value is a random character string and cannot be an empty string. |
| filters | Array<[FilterInfo](#filterinfo)> | No | Yes | Additional filter conditions. |
| deepSize | number | No | Yes | Maximum number of results returned by the recall phase to the re-ranking phase. The default value is **500**. The value must be a positive integer. |

#### VectorQuery

Defines vectors generated based on the query terms.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| column | [ColumnName](#columnname) | No | No | Name of the vector field to be matched. The value must be a field of the vector type existing in the specified vector database. |
| value | Float32Array | No | Yes | Vector value in the vector column. If the **value** field is not defined, the system attempts to generate a vector based on the original query. Currently, the value can be automatically generated on PCs. In HarmonyOS 6.0.0 Beta2 and later versions, this parameter is changed from mandatory to optional. |
| similarityThreshold | number | No | Yes | Vector threshold, which is used to filter dissimilar vectors. The default value is **1**. The value range is [0, Minimum value of valid **thresholds** in [VectorRerankParameter](#vectorrerankparameter)], including the boundary values. |

#### RerankMethod

Defines re-ranking strategy parameters.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| rerankType | [RerankType](#reranktype) | No | No | Re-ranking algorithm, which is defined by the enumeration [RerankType](#reranktype). The value options include **RRF** and **FUSED_SCORE**, indicating the RRF ranking algorithm and score fusion ranking algorithm, respectively. The default value is **RRF**. |
| parameters | Record<[ChannelType](#channeltype), [RerankParameter](#rerankparameter)> | No | Yes | Re-ranking parameters corresponding to a recall channel. If the channel type specified for **RetrievalCondition** is not configured with re-ranking parameters in **parameters**, the default values of the re-ranking parameters corresponding to the channel type are automatically filled. For the default values of inverted index re-ranking parameters, please refer to [InvertedIndexRerankParameter](#invertedindexrerankparameter). For the default values of vector re-ranking parameters, please refer to [VectorRerankParameter](#vectorrerankparameter). |
| isSoftmaxNormalized | boolean | No | Yes | Indicates whether to use the **softmax** function to normalize the final re-ranking score in **FUSED_SCORE** mode. The default value is **false**. The value **true** indicates that the **softmax** function is used to normalize the final re-ranking score, and **false** indicates that the **softmax** function is not used. |

#### RerankType

Defines re-ranking algorithm types.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

| Name | Value | Description |
| --- | --- | --- |
| RRF | 0 | Reciprocal Rank Fusion (RRF) method, which ranks results based on their positions from multiple recall channels. This method is applicable to scenarios that require high result diversity and equal output of each result. |
| FUSION_SCORE | 1 | Score fusion ranking method, which ranks results based on their scores from multiple recall channels. This method is applicable to scenarios that require high correlation accuracy, reliable recall scores, and stable result ranking. |

#### RerankParameter

type RerankParameter = InvertedIndexRerankParameter| VectorRerankParameter

Defines re-ranking algorithm parameter settings.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

| Type | Description |
| --- | --- |
| [InvertedIndexRerankParameter](#invertedindexrerankparameter) | The re-ranking parameter is **InvertedIndexRerankParameter**. |
| [VectorRerankParameter](#vectorrerankparameter) | The re-ranking parameter is **VectorRerankParameter**. |

#### InvertedIndexRerankParameter

Defines re-ranking algorithm parameters for inverted indexes.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| invertedIndexWeights | Record<[RecallName](#recallname), number> | No | No | Re-ranking weight of each recall channel, which reflects the importance of each recall channel during re-ranking. The **key** parameter indicates the [RecallName](#recallname) in **RecallCondition** for each recall channel, and the **value** parameter indicates the weight of the corresponding recall channel. The weight value must be a non-negative number. If the weight of a recall channel is not defined, the default value **1** is used. |

#### VectorRerankParameter

Defines re-ranking algorithm parameters for vectors.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| vectorWeights | Record<[RecallName](#recallname), number> | No | No | Re-ranking weight of each recall channel, which reflects the importance of each recall channel during re-ranking. The **key** parameter indicates the [RecallName](#recallname) in **RecallCondition** for each recall channel, and the **value** parameter indicates the weight of the corresponding recall channel. The weight value must be a non-negative number. If the weight of a recall channel is not defined, the default value **1** is used. |
| thresholds | Array<number> | No | Yes | Tiered thresholds for vector recall. Set three values in [0, 1] as the minimum **cosine()** similarity for high, medium, and low relevance tiers. Higher values indicate stronger relevance. If you set two values, two thresholds are defined for the high and medium tiers. All remaining results are assigned to the low tier. If you set one value, one threshold is defined for the high tier. All remaining results are assigned to the low tier. If you set more than three values, only the first three values (sorted in descending order) are used, and other values are ignored. If you do not set any value, the default value [0.6, 0.45, 0.4] is used. |
| numberInspector | Record<[RecallName](#recallname), [ColumnName](#columnname)> | No | Yes | Numerical match demotion strategy configuration for vector recall. If a numerical value is present in the query but does not match the corresponding number in the target field, the relevance score of the retrieved result will be demoted. The value of **key** is the value of [RecallName](#recallname) in the vector recall condition, and **value** is the name of the corresponding pattern matching field. By default, the value is empty. |

#### RdbRecords

Describes the retrieval result.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| records | Array<[ItemInfo](#iteminfo)> | No | No | Retrieval result. |
| missedGroundTruths | Array<[ItemInfo](#iteminfo)> | No | Yes | No information about the specified document is retrieved. |

#### ItemInfo

Describes specified content of each data record in the retrieval result.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| primaryKey | string | No | No | Primary key of the retrieval result. |
| columns | Record<string, [relationalStore.ValueType](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/arkts-apis-data-relationalstore-t#valuetype)> | No | No | Recall column and its content. |
| score | number | No | No | Final score after re-ranking, reflecting the similarity between the re-ranked records and query terms. The value of **score** must be greater than or equal to **0**. |
| recallScores | Record<[ChannelType](#channeltype), Record<string, [RecallScore](#recallscore)>> | No | No | Score for each recall channel, reflecting the assessment of the result's relevance. The value of **key** is the value of **scoreKey** for **RecallCondition** of this recall channel. If **scoreKey** of **RecallCondition** for a specific recall channel is absent in **RetrievalCondition**, the recall channel considers the result insufficiently relevant and does not recall the result. |
| features | Record<string, number> | No | No | Scores of different inverted index strategies, which are used to evaluate the performance of search results under different strategies. Currently, the following inverted index strategies and scores are supported: -**exact_phase**: score of the exact match strategy. -**out_of_order_phase**: score of the unordered match strategy. -**token_bm25**: score of the BM25 strategy. -**core_count**: total number of core terms in a single match field of a document. |
| similarityLevel | [SimilarityLevel](#similaritylevel) | No | No | Relevance tiers of retrieval results, which are categorized based on both semantic similarity and text matching degree, facilitating further filtering. The value can be **NONE** (reserved), **LOW** (semantically similar), **MEDIUM** (moderately semantically similar), or **HIGH** (semantically different). |

#### RecallScore

Describes the score of the recall phase.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

| Name | Type | Read-Only | Optional | Description |
| --- | --- | --- | --- | --- |
| score | number | No | No | Recall score. |
| isReverseQuery | boolean | No | No | Indicates whether the score comes from reverse lookup. The value **true** indicates that the score comes from reverse lookup, and **false** indicates that the score comes from the original recall process. |

#### SimilarityLevel

Defines the relevance tiers (high, medium, and low) of retrieval results, which are categorized based on both semantic similarity and text matching degree, facilitating further filtering.

**Model restriction:** This API can be used only in the stage model.

**System capability**: SystemCapability.DataAugmentation.Retrieval

**Since:** 6.0.0(20)

| Name | Value | Description |
| --- | --- | --- |
| NONE | 0 | This parameter is reserved and has no specific meaning. |
| LOW | 1 | The semantic vector distance between the result and the query is small, indicating higher semantic similarity. This level indicates that the retrieval result has high semantic relevance with the query terms. |
| MEDIUM | 2 | The semantic vector distance between the result and the query is moderate, indicating medium semantic similarity. This level indicates that the retrieval result has medium semantic relevance with the query terms. |
| HIGH | 3 | The semantic vector distance between the result and the query is large, indicating significant semantic differences and low relevance. This level indicates that the retrieval result has low semantic relevance with the query terms. |
