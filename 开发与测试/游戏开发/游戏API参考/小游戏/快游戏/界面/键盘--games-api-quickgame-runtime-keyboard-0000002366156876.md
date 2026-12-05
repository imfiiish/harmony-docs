---
title: "键盘"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-games/games-api-quickgame-runtime-keyboard-0000002366156876
fileName: games-api-quickgame-runtime-keyboard-0000002366156876
lang: cn
section: "开发与测试 > 游戏开发 > 游戏API参考 > 小游戏 > 快游戏 > 界面"
updated: "2026-10-26 08:59:36"
---
# 键盘

从1078版本开始，接口前缀由hbs修改为qg，原hbs仍支持。

#### 接口定义

| 接口 | 描述 |
| --- | --- |
| [qg.hideKeyboard(Object object)](#section169301539475) | 隐藏软键盘。 |
| [qg.showKeyboard(Object object)](#section816150185312) | 显示软键盘。 |
| [qg.updateKeyboard(Object object)](#section15453121412595) | 更新键盘输入框显示的默认值。 |
| [qg.onKeyboardInput(function callback)](#section03051834550) | 监听键盘输入事件。 |
| [qg.offKeyboardInput(function callback)](#section154071347574) | 取消监听键盘输入事件。 |
| [qg.onKeyboardConfirm(function callback)](#section392018564012) | 监听用户点击键盘 confirm 按钮时的事件。 |
| [qg.offKeyboardConfirm(function callback)](#section66591019613) | 取消监听用户点击键盘 confirm 按钮时的事件。 |
| [qg.onKeyboardComplete(function callback)](#section6651746869) | 监听键盘收起的事件。 |
| [qg.offKeyboardComplete(function callback)](#section569918122086) | 取消监听键盘收起的事件。 |

#### qg.hideKeyboard(Object object)

- 描述
  隐藏软键盘。
- 参数object
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | success | function | O | 接口调用成功的回调函数。 |
  | fail | function | O | 接口调用失败的回调函数。 |
  | complete | function | O | 若有函数传入，将在成功、失败后调用该函数。 |
- 示例代码
  ```
  qg.hideKeyboard({
          success : function () {
                  console.log("hideKeyboard success" );
          },
          fail:function(){
                  console.log("hideKeyboard fail");
          },
          complete:function() {
                  console.log("hideKeyboard complete");
          }
  });
  ```

#### qg.showKeyboard(Object object)

- 描述
  显示软键盘。
- 参数object
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | defaultValue | string | M | 键盘输入框显示的默认值。 |
  | maxLength | number | M | 键盘中文本的最大长度。 |
  | multiple | boolean | M | 是否为多行输入。 |
  | confirmHold | boolean | M | 当点击完成时键盘是否保持。 |
  | confirmType | string | M | 键盘右下角confirm按钮的类型，只影响按钮的文本内容，请参见[confirmType合法值](#ZH-CN_TOPIC_0000002366156876__zh-cn_topic_0000001130573699_li155098882212)。 |
  | success | function | O | 接口调用成功的回调函数。 |
  | fail | function | O | 接口调用失败的回调函数。 |
  | complete | function | O | 若有函数传入，将在成功、失败后调用该函数。 |
  - confirmType合法值
    | 属性名称 | 说明 |
    | --- | --- |
    | done | 完成。 |
    | next | 下一个。 |
    | search | 搜索。 |
    | go | 前往。 |
    | send | 发送。 |
- 示例代码
  ```
  qg.showKeyboard ({
          defaultValue : 'default value',
          maxLength : 666,
          multiple : true,
          confirmHold : true,
          confirmType : 'done',
          success : function () {
                  console.log("showKeyboard  success" );
          },
          fail:function(){
                  console.log("showKeyboard  fail");
          },
          complete:function() {
                  console.log("showKeyboard  complete");
          }
  });
  ```

#### qg.updateKeyboard(Object object)

- 描述
  更新键盘输入框显示的默认值。

- 参数object
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | value | string | M | 键盘输入的当前值。 |
  | success | function | O | 接口调用成功的回调函数，请参见[success回调函数参数](#ZH-CN_TOPIC_0000002366156876__zh-cn_topic_0000001130573699_li1947810311435)。 |
  | fail | function | O | 接口调用失败的回调函数，请参见[fail回调函数参数](#ZH-CN_TOPIC_0000002366156876__zh-cn_topic_0000001130573699_li9890994615)。 |
  | complete | function | O | 若有函数传入，将在成功、失败后调用该函数。 |
  - success回调函数参数
    | 参数 | 类型 | 说明 |
    | --- | --- | --- |
    | errMsg | string | 调用成功固定返回“updatekeyboard:ok”。 |
  - fail回调函数参数
    | 参数 | 类型 | 说明 |
    | --- | --- | --- |
    | errMsg | string | 调用失败固定返回“updatekeyboard:fail”。 |
- 示例代码
  ```
  qg.updateKeyboard ({
          value : 'update value',
          success : function (res) {
                  console.log("updateKeyboard  success" + res.errMsg);
          },
          fail:function(res){
                  console.log("updateKeyboard  fail" + res.errMsg);
          },
          complete:function() {
                  console.log("updateKeyboard  complete");
          }
  });
  ```

#### qg.onKeyboardInput(function callback)

- 描述
  监听键盘输入事件。
- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | callback | function | M | 键盘输入事件的回调函数，请参见[callback回调函数参数](#ZH-CN_TOPIC_0000002366156876__zh-cn_topic_0000001130573699_li172121011819)。 |
  - callback回调函数参数
    | 参数 | 类型 | 说明 |
    | --- | --- | --- |
    | value | string | 键盘输入的当前值。 |
- 示例代码
  ```
  qg.onKeyboardInput(
          function(res){console.log("onKeyboardInput value = " + res.value);}
  );
  ```

#### qg.offKeyboardInput(function callback)

- 描述
  取消监听键盘输入事件。

- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | callback | function | M | OnKeyboardInput传入的监听函数。 |

#### qg.onKeyboardConfirm(function callback)

- 描述
  监听用户点击键盘confirm按钮时的事件。
- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | callback | function | M | 键盘输入事件的回调函数，请参见[callback回调函数参数](#ZH-CN_TOPIC_0000002366156876__zh-cn_topic_0000001130573699_li1670195119103)。 |
  - callback回调函数参数
    | 参数 | 类型 | 说明 |
    | --- | --- | --- |
    | value | string | 键盘输入的当前值。 |
- 示例代码
  ```
  qg.onKeyboardConfirm(
          function(res){console.log("onKeyboardConfirm value = " + res.value);}
  );
  ```

#### qg.offKeyboardConfirm(function callback)

- 描述
  取消监听用户点击键盘 confirm 按钮时的事件。
- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | callback | function | M | OnKeyboardConfirm传入的监听函数。 |

#### qg.onKeyboardComplete(function callback)

- 描述
  监听键盘收起的事件。
- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | callback | function | M | 监听键盘收起的事件的回调函数，请参见[callback回调函数参数](#ZH-CN_TOPIC_0000002366156876__zh-cn_topic_0000001130573699_li12543417181316)。 |
  - callback回调函数参数
    | 参数 | 类型 | 说明 |
    | --- | --- | --- |
    | value | string | 键盘输入的当前值。 |
- 示例代码
  ```
  qg.onKeyboardComplete(
           function(res){console.log("onKeyboardComplete value = " + res.value);}
  );
  ```

#### qg.offKeyboardComplete(function callback)

- 描述
  取消监听键盘收起的事件。
- 参数
  | 参数 | 类型 | 必填(M)/选填(O) | 说明 |
  | --- | --- | --- | --- |
  | callback | function | M | OnKeyboardComplete传入的监听函数。 |
