---
title: "Using TaskPool for Multiple Time-Consuming Tasks"
source: https://developer.huawei.com/consumer/en/doc/doccenter-capabilities/multi-time-consuming-tasks
fileName: multi-time-consuming-tasks
lang: en
section: "Guides and API references > Guides > Application Framework > ArkTS > ArkTS Concurrency > Inter-Thread Communication > Communication Between Threads"
updated: "2026-12-02 11:51:30"
---
# Using TaskPool for Multiple Time-Consuming Tasks

When multiple tasks are executed simultaneously, the execution time and the time to return data may vary due to differences in task complexity. If the host thread requires data from all tasks once they are completed, this can be achieved using [TaskGroup](https://developer.huawei.com/consumer/en/doc/doccenter-references/api/js-apis-taskpool#taskgroup10).

Additionally, if the volume of data to be processed is large (for example, a list with 10,000 items), processing all the data in a single task can be time-consuming. Instead, you can split the original data into multiple sublists and assign each sublist to an independent task. After all tasks are completed, you can combine the results into a complete dataset. This approach can reduce processing time and enhance user experience.

This example uses image loading of multiple tasks to illustrate the process.

1. Implement the task to be executed in a child thread.
  ```
  export class IconItemSource {
    image: string | Resource = '';
    text: string | Resource = '';
  
    constructor(image: string | Resource = '', text: string | Resource = '') {
      this.image = image;
      this.text = text;
    }
  }
  ```
  ```
  import { IconItemSource } from './IconItemSource';
  
  // Add the @Concurrent decorator to the method executed in the Task. Otherwise, it cannot be called properly.
  @Concurrent
  export function loadPicture(count: number): IconItemSource[] {
    let iconItemSourceList: IconItemSource[] = [];
    // Traverse and add data of 6*count IconItems.
    for (let index = 0; index < count; index++) {
      const numStart: number = index * 6;
      // Use 6 image resources in this loop.
      iconItemSourceList.push(new IconItemSource('$media:startIcon', `item${numStart + 1}`));
      iconItemSourceList.push(new IconItemSource('$media:background', `item${numStart + 2}`));
      iconItemSourceList.push(new IconItemSource('$media:foreground', `item${numStart + 3}`));
      iconItemSourceList.push(new IconItemSource('$media:startIcon', `item${numStart + 4}`));
      iconItemSourceList.push(new IconItemSource('$media:background', `item${numStart + 5}`));
      iconItemSourceList.push(new IconItemSource('$media:foreground', `item${numStart + 6}`));
    }
    return iconItemSourceList;
  }
  ```
2. Add the tasks to a task group and execute them collectively. When all the tasks in the task group finish executing, their results are placed in an array and sent back to the host thread. In this way, the host thread can access the combined results of all tasks at once, rather than receiving results individually as each task completes.
  ```
  import { taskpool } from '@kit.ArkTS';
  import { IconItemSource } from './IconItemSource';
  import { loadPicture } from './IndependentTask';
  
  let iconItemSourceList: IconItemSource[] = [];
  
  let taskGroup: taskpool.TaskGroup = new taskpool.TaskGroup();
  taskGroup.addTask(new taskpool.Task(loadPicture, 30));
  taskGroup.addTask(new taskpool.Task(loadPicture, 20));
  taskGroup.addTask(new taskpool.Task(loadPicture, 10));
  taskpool.execute(taskGroup).then((ret: object) => {
    let retA = ret as IconItemSource[][];
    let tmpLength = (retA).length
    for (let i = 0; i < tmpLength; i++) {
      for (let j = 0; j < retA[i].length; j++) {
        if (retA[i][j]) {
          iconItemSourceList.push(retA[i][j]);
        }
      }
    }
    // The length of iconItemSourceList is 360
    console.info('The length of iconItemSourceList is ' + (iconItemSourceList?.length ?? 0));
  })
  ```
