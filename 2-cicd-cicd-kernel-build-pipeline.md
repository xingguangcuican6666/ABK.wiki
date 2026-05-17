# CI/CD 内核构建流水线 / CI/CD Kernel Build Pipeline

Relevant source files

  * [.github/workflows/Auto_Trigger.yml](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/.github/workflows/Auto_Trigger.yml>)
  * [.github/workflows/build.yml](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/.github/workflows/build.yml>)
  * [.github/workflows/get-manager.yml](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/.github/workflows/get-manager.yml>)
  * [.github/workflows/main.yml](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/.github/workflows/main.yml>)

## 中文

ABK 的核心能力在于其高度自动化的 GitHub Actions 构建流水线。该系统不仅负责从 Google 官方 AOSP 源同步内核源码，还负责集成多种安全增强（如 DDK LSM）、性能优化（如 ZRAM LZ4K）以及 Root 方案（KernelSU 变体）。整个流水线被设计为模块化架构，允许通过 Android 管理器应用或 GitHub 网页端进行精细化配置。

### 流水线架构概览

ABK 的 CI/CD 系统由三个主要层级组成：

  1. **编排层 (Orchestration Layer)** ：由 `main.yml` 负责，处理用户输入、版本选择以及发布逻辑。
  2. **调度层 (Dispatch Layer)** ：特定版本的包装器（如 `kernel-a14-6.1.yml`），将通用构建逻辑映射到具体的 Android/内核基准。
  3. **执行层 (Execution Layer)** ：`build.yml` 是核心引擎，执行实际的源码同步、补丁注入、编译和打包。

### 核心组件

  * **主控中心 (`main.yml`)**: 作为统一入口点，它定义了所有可选功能开关，如 ZRAM 增强、DDK 防格机、NTsync 等。它还调用 `get-manager.yml` 来同步最新的 KernelSU 管理器。
  * **通用构建引擎 (`build.yml`)**: 一个高度参数化的 `workflow_call` 模板。它支持传统的 `Legacy` 构建和现代的 `Kleaf` (Bazel) 构建系统。
  * **版本获取器 (`get-manager.yml`)**: 自动计算 KernelSU 和 SUSFS 的版本号，并下载对应的管理应用 APK。

* * *

## English

The core capability of ABK lies in its highly automated GitHub Actions-based build pipeline. This system is responsible for synchronizing kernel source from official AOSP repositories, integrating security enhancements (e.g., DDK LSM), performance optimizations (e.g., ZRAM LZ4K), and Root solutions (KernelSU variants). The entire pipeline is designed with a modular architecture, allowing fine-grained configuration via the Android manager app or the GitHub web interface.

### Pipeline Architecture Overview

The ABK CI/CD system consists of three primary layers:

  1. **Orchestration Layer** : Handled by `main.yml`, which processes user inputs, version selection, and release logic.
  2. **Dispatch Layer** : Per-version wrappers (e.g., `kernel-a14-6.1.yml`) that map generic build logic to specific Android/Kernel baselines.
  3. **Execution Layer** : `build.yml` serves as the core engine, performing actual source synchronization, patch injection, compilation, and packaging.

### Core Components

  * **Main Controller (`main.yml`)**: Acts as the unified entry point, defining all optional feature toggles such as ZRAM enhancement, DDK anti-brick, NTsync, etc. It also invokes `get-manager.yml` to sync the latest KernelSU managers.
  * **Generic Build Engine (`build.yml`)**: A highly parameterized `workflow_call` template. It supports both traditional `Legacy` builds and the modern `Kleaf` (Bazel) build systems.
  * **Manager Acquirer (`get-manager.yml`)**: Automatically calculates version numbers for KernelSU and SUSFS and downloads the corresponding manager application APKs.

* * *

### 流水线实体关系 / Pipeline Entity Relationship

以下图表展示了流水线中各工作流文件如何相互协作： The following diagram illustrates how the workflow files collaborate within the pipeline:

**Workflow Interaction Map**

_DeepWiki client-side-rendered block omitted in static export._

**Sources:**

  * [.github/workflows/main.yml#L1-L153](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/.github/workflows/main.yml#L1-L153>)
  * [.github/workflows/build.yml#L1-L130](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/.github/workflows/build.yml#L1-L130>)
  * [.github/workflows/get-manager.yml#L1-L20](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/.github/workflows/get-manager.yml#L1-L20>)

* * *

### 详细子页面 / Detailed Child Pages

页面 / Page| 描述 / Description
---|---
[主构建工作流（build.yml）/ Main Build Workflow (build.yml)](<2.1-build.yml-main-build-workflow-(build.yml).md>)| 深入解析 `build.yml` 的内部逻辑、参数处理和编译生命周期。
Deep dive into `build.yml` internal logic, parameter handling, and build lifecycle.
[分版本内核工作流 / Per-Version Kernel Workflows](<2.2-per-version-kernel-workflows.md>)| 了解 ABK 如何管理不同 Android 版本的特定构建需求。
Learn how ABK manages specific build requirements for different Android versions.
[发布编排与管理器获取 / Release Orchestration & Manager Acquisition](<2.3-release-orchestration-and-manager-acquisition.md>)| 探讨如何将构建产物打包、生成发布日志并上传至 GitHub Releases。
Explore how artifacts are packaged, release notes generated, and uploaded to GitHub.
[构建配置与定制 / Build Configuration & Customization](<2.4-build-configuration-and-customization.md>)| 学习如何通过配置文件和脚本注入自定义功能。
Learn how to inject custom features via configuration files and scripts.

* * *

### 自动化触发机制 / Automated Trigger Mechanism

除了手动触发外，ABK 还包含一个自动监控机制，用于跟踪上游 KernelSU 变体的更新。 In addition to manual triggers, ABK includes an automated monitoring mechanism to track updates from upstream KernelSU variants.

**Auto-Trigger Logic**

_DeepWiki client-side-rendered block omitted in static export._

**Sources:**

  * [.github/workflows/Auto_Trigger.yml#L1-L65](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/.github/workflows/Auto_Trigger.yml#L1-L65>)
  * [.github/workflows/Auto_Trigger.yml#L67-L84](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/.github/workflows/Auto_Trigger.yml#L67-L84>)

* * *

### 构建配置摘要示例 / Build Configuration Summary Example

当流水线启动时，`build-kernel` 任务会首先输出一个配置摘要，确保构建参数符合预期。 When the pipeline starts, the `build-kernel` job first outputs a configuration summary to ensure build parameters meet expectations.

参数 / Parameter| 代码引用 / Code Reference| 作用 / Purpose
---|---|---
`android_version`| [build.yml#L11-L13](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/build.yml#L11-L13>)| 目标 Android 版本 (如 android14) / Target Android version
`ksu_variant`| [build.yml#L25-L27](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/build.yml#L25-L27>)| 选择 KSU 变体 (Official/Next/Suki) / Select KSU variant
`use_zram`| [build.yml#L48-L51](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/build.yml#L48-L51>)| 是否启用 ZRAM 增强 / Enable ZRAM enhancement
`use_ddk`| [build.yml#L56-L59](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/build.yml#L56-L59>)| 是否启用 DDK LSM 防格机 / Enable DDK LSM anti-brick
`virtualization`| [build.yml#L84-L87](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/build.yml#L84-L87>)| 虚拟化槽位补丁配置 / Virtualization slot patch config

**Sources:**

  * [.github/workflows/build.yml#L175-L200](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/.github/workflows/build.yml#L175-L200>) (Summary output logic)
  * [.github/workflows/build.yml#L213-L220](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/.github/workflows/build.yml#L213-L220>) (Combo validation logic)
