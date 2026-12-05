---
title: "Obtaining Real-Time Frame Data from the Emulator"
source: https://developer.huawei.com/consumer/en/doc/doccenter-deveco-studio/ide-emulator-video
fileName: ide-emulator-video
lang: en
section: "Tools > Development tool > DevEco Studio (Windows/macOS Edition) > Coding and Debugging > Running Your App on the Emulator"
updated: "2026-12-03 06:51:09"
---
# Obtaining Real-Time Frame Data from the Emulator

Since version 26.0.1, the Emulator supports screen frame data output via shared memory. This capability enables real-time frame acquisition for remote server development, automated testing, screen capture, transcoding, and other scenarios. When launched with the **-streamOutput** parameter, the emulator writes primary screen frame data in real time to named shared memory for reading by external processes. You can fetch real-time frame data of the emulator directly through local scripts, without a connected display or extra capture tools.

Before using the capability described in this topic, you need basic knowledge of image development.

#### Constraints

- This capability is supported on Linux and macOS; Windows is not supported for the time being.
- If multiple user accounts exist on the computer, only processes running under the same user can access the emulator's shared memory.

#### How to Develop

1. Start the emulator and enable shared memory writing.
  Add the **-streamOutput** parameter when starting the emulator to enable the shared memory write capability.
  ```
  # Basic usage
  Emulator -start <instanceName> -streamOutput
  # Customize the HDC port (multi-instance scenario).
  Emulator -start <instanceName> -streamOutput -hdcPort 10001
  ```
2. Determine the name of the shared memory.
  The naming format of the shared memory is **emu-shm-frame-*<Port number of the emulator>**.
  **<Port number of the emulator>** is specified by **-hdcPort**. If no port number is specified, the default port number is used. You can run the **hdc** command to query the port number.
  ```
  # Query the connected devices.
  hdc list targets
  # Query the emulator name corresponding to a specified port number.
  hdc -t <Port number of the emulator> shell "param get | grep hvd"
  ```
  Example:
  ```
  $ hdc list targets
  127.0.0.1:5555
  $ hdc -t 127.0.0.1:5555 shell "param get | grep hvd"
      ohos.qemu.hvd.name = Mate 90 RS
  ```
3. Implement the local read logic.
  Read frame data from the shared memory segment. The data structure of the shared memory is as follows:
  ```
  // Header structure of the shared memory.
  struct FrameHeader {
      uint32_t magic;         // Memory identifier: fixed at 0x52464D48 (ASCII "RMFH"). Only when equal to this value does it indicate the emulator's shared memory. This prevents access to invalid memory segments.
      uint32_t ready;         // Ready flag: 0 indicates that the emulator is writing data, and 1 indicates that the frame has been written.
      uint64_t frame_index;   // Frame index: monotonically incremented each time the emulator writes a frame.
      uint64_t timestamp;     // Timestamp: time when the frame is written, in microseconds (Unix epoch).
      uint32_t width;         // Frame width (in pixels).
      uint32_t height;        // Frame height (in pixels).
      uint32_t format;        // Pixel format: currently fixed at 0, indicating RGBA8888.
      uint32_t encode;        // Encoding mode: currently fixed at 0, indicating raw (unencoded) data.
      uint32_t payload_size;  // Pixel data length (in bytes): equal to width × height × 4 (4 bytes per pixel for RGBA).
  };
  
  // Structure of the shared memory: header followed by the pixel data.
  struct Frame {
      FrameHeader hdr;
      // payload is not an actual pointer field stored in shared memory. Instead, it represents the pixel data region following FrameHeader, accessed via the hdr + 1 offset.
      char *payload;          // Frame pixel data.
  };
  ```
4. Process the obtained frames (such as display, transcoding, or transmission) as required.

#### Sample Code

The following is sample code for locally reading frame data from the shared memory:

```
#include <sys/mman.h>
#include <sys/stat.h>
#include <fcntl.h>
#include <unistd.h>
#include <cstdint>
#include <cstdio>

// Data structure. You can also read data such as width and height from the shared memory separately.
#pragma pack(push, 1)
struct FrameHeader {
    uint32_t magic;
    uint32_t ready;
    uint64_t frame_index;
    uint64_t timestamp;
    uint32_t width;
    uint32_t height;
    uint32_t format;
    uint32_t encode;
    uint32_t payload_size;
};
#pragma pack(pop)

// Standard read flow (Reader flow):
// Validating magic: verify that magic == 0x52464D48 to prevent accessing invalid memory segments.
// Polling for readiness: check the ready field to confirm whether the emulator has finished writing; skipping this check may result in corrupted data being read.
// Deduplicating frames: verify that frame_index differs from the last consumed frame index to avoid processing the same frame repeatedly.
// Performing out-of-bounds check: verify that payload_size == width × height × 4 and does not exceed the size of the shared memory segment.
// Reading pixels: read width × height × 4 bytes of RGBA pixel data from the shared memory.
// Recording the progress: record the current frame_index as the "consumed frame index" for deduplication in the next iteration.

int main()
{
    // Name of the shared memory, which serves as the read entry and needs to be replaced with the actual name.
    const char *name = "/emu-shm-frame-5555";
    int fd = shm_open(name, O_RDONLY, 0600);
    if (fd < 0) {
        perror("shm_open");
        return 1;
    }

    struct stat st;
    fstat(fd, &st);  // The segment size is dynamic; query it using fstat.
    size_t mapSize = st.st_size;
    void *mapped = mmap(nullptr, mapSize, PROT_READ, MAP_SHARED, fd, 0);
    if (mapped == MAP_FAILED) {
        perror("mmap");
        return 1;
    }

    FrameHeader *hdr = static_cast<FrameHeader *>(mapped);
    // Skip FrameHeader to point to the start of the pixel data.
    uint8_t *payload = reinterpret_cast<uint8_t *>(hdr + 1);
    uint64_t lastIndex = 0;

    while (true) {
        // 1. Validate the emulator memory identifier (magic).
        if (hdr->magic != 0x52464D48) {
            usleep(1000);
            continue;
        }
        // 2. Check whether the emulator has finished writing (polling for readiness).
        if (hdr->ready != 1) {
            usleep(1000);
            continue;
        }
        // 3. Check whether the frame has been read (deduplication).
        if (hdr->frame_index == lastIndex) {
            usleep(1000);
            continue;
        }
        // 4. perform out-of-bounds check.
        if (hdr->payload_size != (uint64_t)hdr->width * hdr->height * 4 ||
            hdr->payload_size > mapSize - sizeof(FrameHeader)) {
            usleep(1000);
            continue;
        }

        lastIndex = hdr->frame_index;  // 5. Record the index of the consumed frame.
        // 6. Process pixels. payload points to width × height × 4 bytes of RGBA data.
        printf("frame %llu: %ux%u, payload %u bytes\n",
               (unsigned long long)hdr->frame_index, hdr->width, hdr->height,
               hdr->payload_size);

        // After obtaining frame data from the shared memory via a script, you can implement the required operations, such as frame display, video transcoding, or network transmission.
        // Your processing logic (transcoding/display/transmission)...
        // payload is the real-time frame data that has been read.
    }

    munmap(mapped, mapSize);
    close(fd);
    return 0;
}
```
