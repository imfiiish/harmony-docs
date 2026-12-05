---
title: "舒尔特方格专注力训练"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/grid_focus_training-0000002399252313
fileName: grid_focus_training-0000002399252313
lang: cn
section: "行业解决方案 > 行业分类 > 儿童类行业解决方案 > 关键场景示例"
updated: "2026-10-30 07:26:19"
---
# 舒尔特方格专注力训练

#### 场景介绍

本示例基于[Grid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid)组件实现方格专注力训练小游戏，数字方格的行列可调整为3x3、4x4或5x5。游戏规则：在随机生成的数字方格中，从1开始按顺序点击数字。

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f9/v3/jGzJQ3vESU2SNV5O4Szqww/zh-cn_image_0000002776791876.png?HW-CC-KV=V1&HW-CC-Date=20261205T121459Z&HW-CC-Expire=31536000000&HW-CC-Sign=F5D56B6C058FF52B672D06F69090329A5B67282AE62AEEA57866D516304569CB)

#### 实现思路

1. 根据Grid和游戏行数和列数动态生成方格块行列属性。
  ```
  Grid() {
    // ...
  }
  .columnsGap(MarginPadding.FOUR)
  .rowsGap(MarginPadding.EIGHT)
  .padding(MarginPadding.SIXTEEN)
  .columnsTemplate(this.layoutFormat)
  .rowsTemplate(this.layoutFormat);
  ```
2. 根据行列数生成不同的随机的不重复方格数字数组（3x3、4x4、5x5）。
  ```
  export function fillObjectWithRandomNumbers(specificationsNumber: number): GridFocusItem[] {
    // ...
    // Shuffle the number array.
    for (let i = numbers.length - 1; i > 0; i--) {
      let rand = cryptoFramework.createRandom();
      let len = 1; // Generate a random number with a length of one byte.
      let randOutput = rand.generateRandomSync(len);
  
      // Convert the generated random number into a floating-point number within the range (0,1) as follows:
      let safeRandomBetween0and1 =
        Number(randOutput.data[0] / 255); // Assume that the first byte is processed as a decimal number.
  
      const j = Math.floor(safeRandomBetween0and1 * (i + 1));
      if (j <= numbers.length) {
        let temp = numbers[i];
        numbers[i] = numbers[j];
        numbers[j] = temp;
      }
    }
  
    for (let index = 0; index < specificationsNumber * specificationsNumber; index++) {
      let obj: GridFocusItem = new GridFocusItem(numbers[index], true);
      gridItemArr.push(obj);
    }
  
    return gridItemArr;
  }
  ```
3. 游戏逻辑：仅支持按照从小到大的顺序依次点击数字方块。
  ```
  GridItem() {
    // ...
  }
  .onClick(() => {
    if (!this.isStart) {
      if (this.searchNumber === item.textNumber) {
        this.searchNumber += CommonConstant.ONE;
        item.ifOnclick = false;
      }
      if (this.searchNumber === this.gridFocusArr.length + CommonConstant.ONE) {
        this.searchNumber = this.gridFocusArr.length;
        textTimerController.pause();
      }
    }
  });
  ```

#### 环境准备

- 本示例基于DevEco Studio 6.1.1 Release版本进行编译运行。
- 本示例基于API Version 24 Release版本进行开发与验证。

#### 工程目录

```
├──entry/src/main/ets                     // 代码区
│  ├──components
│  │  └──GridFocusCom.ets                 // Grid组件
│  ├──constants
│  │  └──Constants.ets                    // 常量类
│  ├──entryability
│  │  └──EntryAbility.ets       
│  ├──entrybackupability
│  │  └──EntryBackupAbility.ets      
│  ├──model 
│  │  └──GridFocusModel.ets               // 方格工具模型  
│  └──pages
│     └──Pages.ets                        // 主页面
└──entry/src/main/resources               // 应用资源目录
```

#### 参考文档

[@ohos.security.cryptoFramework (加解密算法库框架)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-cryptoframework)

[Grid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid)

#### 示例代码

[舒尔特方格专注力训练示例代码](https://gitcode.com/scenario_samples/GridFocusTraining)
