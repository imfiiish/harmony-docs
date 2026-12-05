---
title: "@performance/reuse-date-instances-check"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-reuse-date-instances-check
fileName: ide-reuse-date-instances-check
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Writing Code > Code Check > Code Linter Check Rules > @performance: Performance Rules"
updated: "2026-12-03 06:51:59"
---
# @performance/reuse-date-instances-check

Reuse existing instances or calculate with timestamps instead of repeatedly creating **Date** objects in loops or frequently invoked methods to reduce the overhead of **Date** object creation.

#### Rule Configuration

```
// code-linter.json5
{
  "rules": {
    "@performance/reuse-date-instances-check": "warn",
  }
}
```

#### Options

This rule is not configurable.

#### Example of Correct Code

```
aboutToAppear(): void {
    // Record the start timestamp.
    this.startTime = Date.now();
    this.intervalId = setInterval(() => {
      // Obtain only the timestamp to avoid creating the Date object.
      const nowTimestamp = Date.now();
      // Reuse the formatted result.
      const currentTimeFormatted = this.formatElapsedTime(nowTimestamp);
      this.currentTimeDisplay = currentTimeFormatted;
      // Use the timestamp for calculation.
      const elapsedMs = nowTimestamp - this.startTime;
      this.elapsedTimeDisplay = this.formatElapsedTime(elapsedMs);
      // Add to history.
      const seconds = Math.floor(nowTimestamp / 1000) % 60;
      if (seconds % 10 === 0) {
        // Log every 10 seconds.
        this.elapsedTimes.push(`${this.elapsedTimeDisplay}-${currentTimeFormatted}`);
      }
    }, 1000);
  }
```

#### Example of Incorrect Code

```
aboutToAppear(): void {
  // Record the start timestamp.
  this.startTime = Date.now();
  // Problem: Multiple Date objects are created every second.
  this.intervalId = setInterval(() => {
    // Create a Date object to display the current time.
    const now = new Date();
    this.currentTimeDisplay = now.toLocaleTimeString();
    // Create another Date object to calculate the elapsed time.
    const currentDate = new Date();
    const elapsedMs = currentDate.getTime() - this.startTime;
    // Create another Date object to format the elapsed time.
    const elapsedDate = new Date(elapsedMs);
    const hours = elapsedDate.getUTCHours();
    const minutes = elapsedDate.getUTCMinutes();
    const seconds = elapsedDate.getUTCSeconds();
    const elapsedFormatted = `${hours.toString().padStart(2, '0')}:${
    minutes.toString().padStart(2, '0')}:${
    seconds.toString().padStart(2, '0')}`;
    // Add to history.
    if (seconds % 10 === 0) {
      // Log every 10 seconds.
      this.elapsedTimes.push(`${elapsedFormatted}-${new Date().toLocaleString()}`);
    }
  }, 1000);
}
```

#### Rule Set

```
plugin:@performance/recommended
plugin:@performance/all
```

For details about how to configure Code Linter check rules, see [Code Linter for ArkTS/TS](https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-code-linter).
