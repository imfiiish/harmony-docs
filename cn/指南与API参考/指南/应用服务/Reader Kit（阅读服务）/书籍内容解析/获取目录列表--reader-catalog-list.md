---
title: "获取目录列表"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/reader-catalog-list
fileName: reader-catalog-list
lang: cn
section: "指南与API参考 > 指南 > 应用服务 > Reader Kit（阅读服务） > 书籍内容解析"
updated: "2026-11-30 07:07:42"
---
# 获取目录列表

当应用需要展示书籍目录列表时，开发者可通过解析能力获取目录节点列表，实现目录列表中章节名称按顺序、层级的展示。当用户点击目录节点时，开发者也需要获取目录位置及资源信息，用于跳转到指定位置。

#### 业务流程

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/21/v3/DtHNV55aQE2fPZ8jH_fBHQ/zh-cn_image_0000002826632849.png?HW-CC-KV=V1&HW-CC-Date=20261205T121213Z&HW-CC-Expire=31536000000&HW-CC-Sign=23456C06FF170E67637EE86673BDB38978E8B44E5F71E4DBA61D2328BBFC0718)

#### 接口说明

获取目录列表及获取指定目录位置及资源信息共涉及4个接口，具体API说明请参考下表。

| 接口名 | 描述 |
| --- | --- |
| [getDefaultHandler](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/reader-book-parser#getdefaulthandler)(path: string): Promise<BookParserHandler> | 获取书籍默认解析器。 |
| [getCatalogList](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/reader-book-parser#getcataloglist)(): CatalogItem[] | 获取书籍目录列表。 |
| [getDomPosByCatalogHref](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/reader-book-parser#getdomposbycataloghref)(href: string): string | 获取阅读起始位置domPos。 |
| [getSpineList](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/reader-book-parser#getspinelist)(): SpineItem[] | 获取书脊内容列表。 |

#### 开发步骤

1. 导入相关模块。
  ```
  import { common } from '@kit.AbilityKit';
  import { bookParser } from '@kit.ReaderKit';
  import { hilog } from '@kit.PerformanceAnalysisKit';
  import { BusinessError } from '@kit.BasicServicesKit';
  ```
2. 通过提前导入到[应用沙箱目录](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/app-sandbox-directory)中的书籍文件，初始化书籍解析器。
  ```
  private defaultHandler: bookParser.BookParserHandler | null = null;
  
  aboutToAppear(): void {
    this.init().then(() => {
    }).catch((error: BusinessError) => {
      hilog.error(0x0000, 'ReaderLog', `init failed, Code: ${error.code}, message: ${error.message}`);
    });
  }
  
  private async init() {
    let context = this.getUIContext().getHostContext() as common.UIAbilityContext;
    let path: string = `${context.filesDir}/abc.epub`;
    try {
      this.defaultHandler = await bookParser.getDefaultHandler(path);
    } catch (error) {
      hilog.error(0x0000, 'ReaderLog', `getDefaultHandler failed, Code: ${error.code}, message: ${error.message}`);
    }
  }
  ```
3. 获取目录列表并进行展示。
  ```
  @State catalogItemList: bookParser.CatalogItem[] = [];
  
  aboutToAppear(): void {
    this.init().then(() => {
      this.getCatalogList();
    }).catch((error: BusinessError) => {
      hilog.error(0x0000, 'ReaderLog', `init or getCatalogList failed, Code: ${error.code}, message: ${error.message}`);
    });
  }
  
  private getCatalogList() {
    try {
      this.catalogItemList = this.defaultHandler?.getCatalogList() || [];
    } catch (error) {
      hilog.error(0x0000, 'ReaderLog', `getCatalogList failed, Code: ${error.code}, message: ${error.message}`);
    }
  }
  
  build() {
    Column() {
      List() {
        ForEach(this.catalogItemList, (item: bookParser.CatalogItem) => {
          ListItem() {
            Column() {
              Row() {
                Row() {
                  Text(' · ')
                    .fontSize(14)
                  Text(item.catalogName)
                    .fontSize(14)
                    .textOverflow({ overflow: TextOverflow.Ellipsis })
                    .padding({ top: 8, bottom: 8 })
                    .maxLines(2)
                    .layoutWeight(1)
                }
  
              }
              .width('100%')
              .height(48)
              .justifyContent(FlexAlign.Center)
              .alignItems(VerticalAlign.Center)
  
              Divider()
            }
            .padding({
              left: item.catalogLevel ? item.catalogLevel * 26 : 10,
              right: item.catalogLevel ? item.catalogLevel * 26 : 10,
              top: 6,
              bottom: 6
            })
            .onClick(async () => {
              // 在此实现点击目录跳转到指定章节功能
              this.jumpToCatalogItem(item);
            })
          }
        })
      }
      .scrollBar(BarState.Off)
      .width('100%')
      .height('100%')
    }
    .width('100%')
    .height('100%')
  }
  ```
4. 获取跳转用的目录位置及资源信息。
  ```
  private jumpToCatalogItem(catalogItem: bookParser.CatalogItem) {
    let domPos = this.getDomPos(catalogItem);
    let resourceIndex = this.getResourceItemByCatalog(catalogItem).index;
    // 通过domPos及resourceIndex信息，即可通过startPlay接口跳转到指定位置
     hilog.info(0x0000, 'ReaderLog', `jumpToCatalogItem domPos:${domPos}, resourceIndex:${resourceIndex}`);
  }
  
  private getDomPos(catalogItem: bookParser.CatalogItem): string {
    try {
      let domPos: string = this.defaultHandler?.getDomPosByCatalogHref(catalogItem.href || '') || '';
      return domPos;
    } catch (error) {
      hilog.error(0x0000, 'ReaderLog', `getDomPos failed, Code: ${error.code}, message: ${error.message}`);
    }
    return '';
  }
  
  /**
   * 获取书籍目录对应的资源条目
   *
   * @param catalogItem 目录条目
   */
  private getResourceItemByCatalog(catalogItem: bookParser.CatalogItem): bookParser.SpineItem {
    let resourceFile = catalogItem.resourceFile || '';
    try {
      let spineList: bookParser.SpineItem[] = this.defaultHandler?.getSpineList() || []
      // 查找目录对应的资源条目
      let resourceItemArr = spineList.filter(item => item.href === resourceFile);
      if (resourceItemArr.length > 0) {
        hilog.info(0x0000, 'ReaderLog', 'getResourceItemByCatalog get resource ', resourceItemArr[0]);
        let resourceItem = resourceItemArr[0];
        return resourceItem;
      } else if (spineList.length > 0) {
        // 如果查找不到，则默认返回第1个资源条目
        hilog.info(0x0000, 'ReaderLog', 'getResourceItemByCatalog get resource in resourceList', spineList[0]);
        return spineList[0];
      }
    } catch (error) {
      hilog.error(0x0000, 'ReaderLog', `getResourceItemByCatalog failed, Code: ${error.code}, message: ${error.message}`);
    }
    // 如果没有资源条目，则返回默认值
    hilog.info(0x0000, 'ReaderLog', 'getResourceItemByCatalog get resource in escape');
    return {
      idRef: '',
      index: 0,
      href: '',
      properties: ''
    };
  }
  ```
