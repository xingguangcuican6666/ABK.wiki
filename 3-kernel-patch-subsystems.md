# 内核补丁子系统 / Kernel Patch Subsystems

Relevant source files

  * [.github/workflows/build.yml](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/.github/workflows/build.yml>)
  * [config/zram.config](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/config/zram.config>)
  * [ddk/patches/xingguang-ddk/0001-xingguang-ddk-api.patch](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/ddk/patches/xingguang-ddk/0001-xingguang-ddk-api.patch>)
  * [ddk/patches/xingguang-ddk/0040-dm-target-callsite.patch](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/ddk/patches/xingguang-ddk/0040-dm-target-callsite.patch>)
  * [ddk/setup.sh](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/ddk/setup.sh>)
  * [ddk/xingguang-ddk/Kconfig](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/ddk/xingguang-ddk/Kconfig>)
  * [ddk/xingguang-ddk/xingguang_ddk.c](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/ddk/xingguang-ddk/xingguang_ddk.c>)
  * [hmbird_patch.c](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/hmbird_patch.c>)
  * [modules/ipset/bin/ipset](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/modules/ipset/bin/ipset>)
  * [modules/ipset/customize.sh](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/modules/ipset/customize.sh>)
  * [modules/ipset/module.prop](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/modules/ipset/module.prop>)
  * [modules/ipset/uninstall.sh](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/modules/ipset/uninstall.sh>)
  * [modules/ntsync/module.prop](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/modules/ntsync/module.prop>)
  * [modules/ntsync/post-fs-data.sh](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/modules/ntsync/post-fs-data.sh>)
  * [modules/ntsync/sepolicy.rule](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/modules/ntsync/sepolicy.rule>)
  * [modules/ntsync/service.sh](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/modules/ntsync/service.sh>)
  * [zram/apply_lz4_neon.sh](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/zram/apply_lz4_neon.sh>)

## 中文

ABK（AnyBase Kernel）不仅是一个构建系统，还集成了一系列深度定制的内核补丁子系统，旨在增强 Android 系统的安全性、性能和功能。这些子系统通过自动化脚本在构建过程中动态注入到内核源码中。

本页面提供这些核心组件的高级概述。每个组件的详细技术实现、补丁逻辑和配置方法请参阅各自的子页面。

### 主要组件概述

  1. **星光 DDK LSM (Linux 安全模块)**

     * **用途** ：一个专为防止 Android 设备“变砖”设计的安全模块。它监控对关键分区（如 `boot`, `vbmeta`, `modem`）的写操作，并根据引导阶段实施强制策略。
     * **核心逻辑** ：在内核 `vfs_write` 和块设备 I/O 路径中插入钩子，识别并拦截未经授权的危险写入。
     * **详情请参阅** ：[星光 DDK LSM / Xingguang DDK LSM](<3.1-ddk-lsm-xingguang-ddk-lsm.md>)
  2. **ZRAM LZ4K 压缩增强**

     * **用途** ：通过引入针对 ARM64 NEON 指令集优化的 LZ4 解压算法，显著提升内存交换（ZRAM）的性能。
     * **核心逻辑** ：使用 `apply_lz4_neon.sh` 脚本修改 `crypto/lz4.c` 和文件系统组件，在支持的硬件上启用汇编加速。
     * **详情请参阅** ：[ZRAM LZ4K 压缩 / ZRAM LZ4K Compression](<3.2-zram-lz4k-zram-lz4k-compression.md>)
  3. **内置内核模块（NTsync 与 IPSet）**

     * **用途** ：集成特定的内核功能以支持高级应用场景（如 Wine/Winlator 的同步性能优化或网络代理的绕过规则）。
     * **核心逻辑** ：在构建时通过 `build.yml` 的功能开关控制，并将配套的 Magisk/KernelSU 模块（包含 SELinux 策略和二进制工具）打包进最终产物。
     * **详情请参阅** ：[内置内核模块（NTsync 与 IPSet）/ Bundled Kernel Modules (NTsync & IPSet)](<3.3-ntsync-ipset-bundled-kernel-modules-(ntsync-and-ipset).md>)

* * *

## English

ABK (AnyBase Kernel) is not merely a build system; it integrates a suite of deeply customized kernel-level patch subsystems designed to enhance the security, performance, and functionality of the Android system. These subsystems are dynamically injected into the kernel source during the build process via automated scripts.

This page provides a high-level overview of these core components. For detailed technical implementations, patching logic, and configuration methods, please refer to the respective child pages.

### Major Components Overview

  1. **Xingguang DDK LSM (Linux Security Module)**

     * **Purpose** : A security module specifically designed to prevent Android devices from "bricking." It monitors write operations to critical partitions (e.g., `boot`, `vbmeta`, `modem`) and enforces mandatory policies based on the boot stage.
     * **Core Logic** : Inserts hooks into the kernel `vfs_write` and block device I/O paths to identify and intercept unauthorized dangerous writes.
     * **For details, see** : [星光 DDK LSM / Xingguang DDK LSM](<3.1-ddk-lsm-xingguang-ddk-lsm.md>)
  2. **ZRAM LZ4K Compression Enhancement**

     * **Purpose** : Significantly improves memory swapping (ZRAM) performance by introducing LZ4 decompression algorithms optimized for the ARM64 NEON instruction set.
     * **Core Logic** : Utilizes the `apply_lz4_neon.sh` script to modify `crypto/lz4.c` and filesystem components, enabling assembly acceleration on supported hardware.
     * **For details, see** : [ZRAM LZ4K 压缩 / ZRAM LZ4K Compression](<3.2-zram-lz4k-zram-lz4k-compression.md>)
  3. **Bundled Kernel Modules (NTsync & IPSet)**

     * **Purpose** : Integrates specific kernel features to support advanced use cases, such as synchronization performance optimization for Wine/Winlator or bypass rules for network proxies.
     * **Core Logic** : Controlled via feature flags in `build.yml` during build time, with accompanying Magisk/KernelSU modules (containing SELinux policies and binary tools) bundled into the final artifact.
     * **For details, see** : [内置内核模块（NTsync 与 IPSet）/ Bundled Kernel Modules (NTsync & IPSet)](<3.3-ntsync-ipset-bundled-kernel-modules-(ntsync-and-ipset).md>)

### 系统架构与代码实体映射 / System Architecture & Code Entity Mapping

#### 补丁注入流程 / Patch Injection Workflow

此图展示了构建系统如何根据配置将不同的子系统注入内核。 This diagram illustrates how the build system injects different subsystems into the kernel based on configuration.

_DeepWiki client-side-rendered block omitted in static export._

**Sources:** [.github/workflows/build.yml#L47-L88](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/.github/workflows/build.yml#L47-L88>) [ddk/setup.sh#L4-L19](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/ddk/setup.sh#L4-L19>) [zram/apply_lz4_neon.sh#L21-L50](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/zram/apply_lz4_neon.sh#L21-L50>)

#### DDK LSM 拦截架构 / DDK LSM Interception Architecture

此图展示了 DDK 如何通过 API 钩子保护底层设备。 This diagram shows how DDK protects underlying devices via API hooks.

_DeepWiki client-side-rendered block omitted in static export._

**Sources:** [ddk/xingguang-ddk/xingguang_ddk.c#L192-L248](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/ddk/xingguang-ddk/xingguang_ddk.c#L192-L248>) [ddk/patches/xingguang-ddk/0001-xingguang-ddk-api.patch#L21-L34](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/ddk/patches/xingguang-ddk/0001-xingguang-ddk-api.patch#L21-L34>)

### 子系统配置汇总 / Subsystem Configuration Summary

功能 / Feature| 关键文件 / Key Files| 构建开关 / Build Flag| 描述 / Description
---|---|---|---
**DDK LSM**| `ddk/setup.sh`, `ddk/xingguang-ddk/`| `use_ddk`| 防止分区写入导致的变砖 / Anti-brick partition protection
**LZ4 NEON**| `zram/apply_lz4_neon.sh`| `use_zram`| ARM64 NEON 汇编加速解压 / ARM64 NEON accelerated decompression
**NTsync**| `modules/ntsync/`| `use_ntsync`| Wine 同步原语支持 / Wine synchronization primitives
**IPSet**| `modules/ipset/`| `use_networking`| 网络防火墙集合支持 / Network firewall set support

**Sources:** [.github/workflows/build.yml#L47-L71](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/.github/workflows/build.yml#L47-L71>) [ddk/setup.sh#L1-L10](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/ddk/setup.sh#L1-L10>) [zram/apply_lz4_neon.sh#L1-L10](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/zram/apply_lz4_neon.sh#L1-L10>) [modules/ntsync/module.prop#L1-L3](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/modules/ntsync/module.prop#L1-L3>)
