---
title: "菜单"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-quickgame-runtime-menu-0000002513343238
fileName: games-api-quickgame-runtime-menu-0000002513343238
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 小游戏 > 快游戏 > 界面"
updated: "2026-10-26 08:59:38"
---
# 菜单

#### 接口定义

| 接口 | 描述 |
| --- | --- |
| [qg.getMenuButtonBoundingClientRect()（1127+）](#section14948251203111) | 获取菜单按钮（右上角胶囊按钮）的布局位置信息。 |
| [qg.openServiceWindow(Object object)（1135+）](#section57791110154417) | 打开福利面板。 |

#### qg.getMenuButtonBoundingClientRect()（1127+）

使用该接口前，请先使用[qg.canIUse('MiniGame.MenuButtonBoundingRect')](https://developer.huawei.com/consumer/cn/doc/quickApp-References/quickgame-api-sysinfo-0000001083874626#section165771434195617)判断该接口是否支持使用。

- 描述
  获取菜单按钮（右上角胶囊按钮）的布局位置信息。坐标信息以屏幕左上角为原点。
- 返回参数
  菜单按钮的布局位置信息。
  | 参数 | 类型 | 说明 |
  | --- | --- | --- |
  | width | number | 宽度，单位：px。 |
  | height | number | 高度，单位：px。 |
  | top | number | 上边界坐标，单位：px。 |
  | right | number | 右边界坐标，单位：px。 |
  | bottom | number | 下边界坐标，单位：px。 |
  | left | number | 左边界坐标，单位：px。 |
- 示例代码
  ```
  if (typeof qg.canIUse === 'function') {
    qg.canIUse({
        capability: 'MiniGame.MenuButtonBoundingRect',
        success: function (data) {
            console.log("canIUse  MiniGame.MenuButtonBoundingRect =" + JSON.stringify(data));
            if (data) {
                   if (typeof qg.getMenuButtonBoundingClientRect === 'function') {
                    try {
                        const res  = qg.getMenuButtonBoundingClientRect();
                        console.log('menuu button info：', JSON.stringify(res));
                    } catch (e) {
                        console.warn('qg.getMenuButtonBoundingClientRect fail:', e);
                    }
                }
            }
        },
        fail: function (data, code) {
            console.log("canIUse fail data =" + JSON.stringify(data), "code = " + code);
        }
    });
  } else {
    console.log('canIUse method is not available');
  }
  ```

#### qg.openServiceWindow(Object object)（1135+）

- 请根据该接口是否支持使用来决定是否展示打开福利面板的按钮，避免因不支持该接口但有按钮展示导致的问题。
- 请在游戏登录后再调用该接口打开福利面板，否则会打开面板失败。

- 描述
  打开福利面板。
- 参数object
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | subTabId | string | O | 子标签标识，用于指定打开福利面板时默认显示的子标签。取值说明如下： limitedActivity：限时活动子标签。 dailyGift：每日礼包。 voucherTask：红包任务。 propMall：道具商城。 若未填写，则打开福利面板时显示默认的标签。 |
- 示例代码
  ```
  if (typeof qg.openServiceWindow === 'function') {
    qg.openServiceWindow({
      subTabId: "limitedActivity"
    });
  }
  ```
