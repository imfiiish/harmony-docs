---
title: "运动计划日历提醒配置"
source: https://developer.huawei.com/consumer/cn/doc/doccenter-industry-solutions/calendar_schedule_events-0000002274539357
fileName: calendar_schedule_events-0000002274539357
lang: cn
section: "行业解决方案 > 行业分类 > 运动健康类行业解决方案 > 关键场景示例"
updated: "2026-10-29 02:18:33"
---
# 运动计划日历提醒配置

#### 场景介绍

在运动健康等类型的应用中，用户需要在日历上快速浏览并安排每日事项，期望日期信息直观易读、能快速定位到目标月份，还期望日程既能长期保存，又能自动同步到系统日历统一提醒。围绕这一场景，本示例基于[Grid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid)组件和[RdbStore](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-data-relationalstore-rdbstore)提供以下能力：

- 自定义日历：基于Grid组件构建月视图网格，结合Swiper滑动切换与LazyForEach懒加载，流畅浏览多个月份且内存开销低。
- 农历显示：日期格子公历下方同步显示对应农历，农历初一显示农历月名（如“正月”），日期信息一目了然。
- 年月快速定位：点击年月标题唤起选择器，通过TextPicker选定目标年月，日历自动平滑滚动到对应月份。
- 添加日程提醒：点击计划项唤起半模态表单，填写标题、地点、优先级与时间段，确认后通过Calendar Kit将日程同步写入系统日历。
- 日程持久化：利用RdbStore对日程进行持久化存储，切换选中日期时按日期查询并刷新当日日程列表。

#### 效果预览

![](https://contentcenter-vali-drcn.dbankcdn.cn/pvt_2/DeveloperAlliance_scene_100_1/f5/v3/JYFcvSa4STmYtJxE42PMYg/zh-cn_image_0000002775316380.png?HW-CC-KV=V1&HW-CC-Date=20261205T121458Z&HW-CC-Expire=31536000000&HW-CC-Sign=84EC84719F699AFC012C16CEF71067E5CE0EDB7296F8036FA8B457714DA65000)

#### 实现思路

- 自定义日历月视图由MyCalendarViewCard实现：使用GridRow与GridCol以7列网格渲染每日格子CalendarItem，非当月格子高度置0隐藏，点击格子完成日期选中。
  ```
  GridRow({ columns: 7 }) {
    ForEach(this.cardViewData, (item: HmCalendarItem) => {
      GridCol() {
        CalendarItem({
          gridDate: item,
          currentMonth: this.currentMonth,
          dateSelected: (dateInfo: HmCalendarItem) => {
            this.dateSelected(dateInfo);
          }
        })
      }
      .height(item.inMonth ? 'auto' : 0);
    }, (item: HmCalendarItem) => JSON.stringify(item));
  };
  ```
- 外层通过Swiper承载多个月份的月视图卡片，配合LazyForEach按需加载，onAnimationStart与onChange回调中同步刷新年月与选中日期。
  ```
  Swiper(this.swiperController) {
    LazyForEach(this.resDataList, (item: HmCalendarItemList) => {
      MyCalendarViewCard({
        cardViewData: item,
        currentMonth: this.currentMonth,
        dateSelected: (dateInfo: HmCalendarItem) => {
          this.dateSelected(dateInfo);
        }
      });
    }, (item: HmCalendarItemList) => JSON.stringify(item));
  }
  .indicator(false)
  .index($$this.swiperCurrentIndex)
  .onAnimationStart((_index: number, targetIndex: number) => {
    this.onSwiperChangeMonth(targetIndex);
    this.dateSelected(this.selectedDate);
  })
  .onChange((index: number) => {
    this.onSwiperChangeMonth(index);
    this.dateSelected(this.selectedDate);
  });
  ```
- 农历显示由LunarUtil实现：每日格子CalendarItem在公历下方渲染农历文本，通过getLunarText调用LunarUtil的getLunarDayText将公历日期转换为农历，农历初一时显示农历月名（如“正月”），非当月日期显示为空。
  ```
  /**
   * Get the lunar day text of the cell, empty for days outside the month.
   */
  getLunarText(): string {
    if (!this.gridDate.inMonth) {
      return '';
    }
    return LunarUtil.getLunarDayText(this.gridDate.year, this.gridDate.month, this.gridDate.date);
  }
  ```
- 年月快速定位：点击年月标题唤起半模态选择器，TextPicker以双列展示可选年份与月份。
  ```
  applyMonthPicker(): void {
    this.jumpTargetYear = this.getPickerFirstYear() + this.pickerYearIndex;
    this.jumpTargetMonth = this.pickerMonthIndex + 1;
    this.jumpSeq += 1;
    this.showMonthPicker = false;
  }
  ```
- 点击完成后applyMonthPicker记录目标年月并递增jumpSeq，关闭选择器。
  ```
  Row() {
    TextPicker({ range: this.getPickerYears(), selected: $$this.pickerYearIndex })
      .layoutWeight(1)
      .height(220)
      .canLoop(false);
  
    TextPicker({ range: this.getPickerMonths(), selected: $$this.pickerMonthIndex })
      .layoutWeight(1)
      .height(220)
      .canLoop(false);
  };
  ```
- jumpSeq变化触发MyCalendarView中的onJumpRequest回调，由findMonthIndex定位目标月份下标，再由Swiper控制器changeIndex平滑切换到目标月份。
  ```
  Swiper(this.swiperController) {
    LazyForEach(this.resDataList, (item: HmCalendarItemList) => {
      MyCalendarViewCard({
        cardViewData: item,
        currentMonth: this.currentMonth,
        dateSelected: (dateInfo: HmCalendarItem) => {
          this.dateSelected(dateInfo);
        }
      });
    }, (item: HmCalendarItemList) => JSON.stringify(item));
  }
  .indicator(false)
  .index($$this.swiperCurrentIndex)
  .onAnimationStart((_index: number, targetIndex: number) => {
    this.onSwiperChangeMonth(targetIndex);
    this.dateSelected(this.selectedDate);
  })
  .onChange((index: number) => {
    this.onSwiperChangeMonth(index);
    this.dateSelected(this.selectedDate);
  });
  ```
- 添加日程提醒：MyCalendar使用bindSheet绑定physiologicalSheet表单，表单内填写日程信息，确认后刷新当日日程列表。
  ```
  .bindSheet(this.isShowSheet, physiologicalSheet({
    currentDate: this.selectedDate,
    sheetClickType: this.sheetClickType,
    cancel: () => {
      this.sheetCancel();
    },
    confirm: async () => {
      this.sheetConfirm();
      this.tmpTime = this.selectedDate.year.toString() + '/' + this.selectedDate.month.toString() + '/' +
      this.selectedDate.date.toString();
      await this.selectedChange();
    }
  }), {
    height: 560,
    dragBar: false,
    showClose: false,
    backgroundColor: Color.Transparent,
    onDisappear: () => {
      this.sheetCancel();
    }
  });
  ```
- 表单确认后由addEvent接口调用calendarManager日程管理能力将日程写入系统日历，未授予日历权限时进行提示。
  ```
  function showNoPermissionToast(uiContext: UIContext): void {
    uiContext.getPromptAction().showToast({
      message: $r('app.string.permission')
    });
  }
  
  export function addEvent(userGrant: boolean, calendarMgr: calendarManager.CalendarManager | null,
    event: calendarManager.Event, uiContext: UIContext): void {
    if (!userGrant) {
      showNoPermissionToast(uiContext);
      return;
    }
    calendarMgr?.getCalendar().then((calendar: calendarManager.Calendar) => {
      calendar.addEvent(event, (err: BusinessError): void => {
        if (err) {
          // ...
          uiContext.getPromptAction().showToast({
            message: $r('app.string.add_failed')
          });
          return;
        }
        uiContext.getPromptAction().showToast({
          message: $r('app.string.success')
        });
      });
    }).catch((err: BusinessError) => {
      // ...
      uiContext.getPromptAction().showToast({
        message: $r('app.string.add_failed')
      });
    });
  }
  ```
- 日程持久化通过RDBStoreUtil实现：应用启动时在aboutToAppear中调用createObjectiveRDB创建数据库实例并完成建表初始化，选中日期或表单确认后调用conditionalNotesQuery按日期查询日程并刷新列表。
  ```
  selectedChange = async (): Promise<void> => {
    await RDBStoreUtil.conditionalNotesQuery(this.tmpTime).then((value) => {
      for (let index = 0; index < value.length; index++) {
        this.selectedDate.matters = value[index];
      }
    });
  };
  
  async aboutToAppear(): Promise<void> {
    await RDBStoreUtil.createObjectiveRDB(this.context);
    this.tmpTime = this.selectedDate.year.toString() + '/' + this.selectedDate.month.toString() + '/' +
    this.selectedDate.date.toString();
    await this.selectedChange();
  }
  ```
- 表单确认时调用insertNote将新日程写入数据库。
  ```
  await RDBStoreUtil.insertNote(this.pendingMatter.title,
    this.pendingMatter.location,
    this.pendingMatter.startTime,
    this.pendingMatter.endTime,
    this.pendingMatter.date,
    this.pendingMatter.priority,
    this.pendingMatter.planContent,
    this.pendingMatter.type);
  ```

#### 环境准备

- 本示例基于 DevEco Studio 6.0.0 Release 及以上版本进行编译运行。
- 本示例基于 API Version 20 Release 及以上版本进行开发与验证。

#### 权限说明

获取读取日历信息权限：[ohos.permission.READ_CALENDAR](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/permissions-for-all-user#ohospermissionread_calendar)。

获取添加、移除或更改日历活动权限：[ohos.permission.WRITE_CALENDAR](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/permissions-for-all-user#ohospermissionwrite_calendar)。

#### 工程目录

```
├──entry/src/main/ets                      // 代码区  
│  ├──component
│  │  ├──MatterItem.ets                    // 日程事项组件
│  │  ├──MyCalendarViewCard.ets            // 日历月视图卡片组件
│  │  └──PhysiologicalSheet.ets            // 添加日程半模态表单
│  ├──entryability
│  │  └──EntryAbility.ets                  // Ability入口
│  ├──entrybackupability
│  │  └──EntryBackupAbility.ets            // 备份扩展能力
│  ├──model
│  │  ├──DataModel.ets                     // 计划与日程数据模型
│  │  └──DataSource.ets                    // 日历数据模型与数据源
│  ├──pages
│  │  ├──Index.ets                         // 首页
│  │  └──MyCalendar.ets                    // 日历页面
│  ├──utils
│  │  ├──AboutEvent.ets                    // 系统日历日程写入
│  │  ├──DateUtil.ets                      // 日期处理工具类
│  │  ├──LunarUtil.ets                     // 农历转换工具类
│  │  ├──RDBStoreUtil.ets                  // 数据库工具类
│  │  └──RequestCalendarPermission.ets     // 日历权限申请
│  └──view
│     ├──MyCalendarView.ets                // 日历滑动视图
│     ├──MyPlan.ets                        // 计划列表组件
│     └──Physiological.ets                 // 路由页
└──entry/src/main/resources                // 应用资源目录
```

#### 参考文档

[Grid](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-grid)

[Swiper](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-container-swiper)

[LazyForEach](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-rendering-control-lazyforeach)

[TextPicker](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-basic-components-textpicker)

[Calendar Kit](https://developer.huawei.com/consumer/cn/doc/doccenter-capabilities/calendarmanager-overview)

[半模态转场](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/ts-universal-attributes-sheet-transition)

[@ohos.calendarManager（日程管理能力）](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/js-apis-calendarmanager)

[Interface (RdbStore)](https://developer.huawei.com/consumer/cn/doc/doccenter-references/api/arkts-apis-data-relationalstore-rdbstore)

#### 示例代码

[运动计划日历提醒配置示例代码](https://gitcode.com/scenario_samples/CalendarScheduleEvents)
