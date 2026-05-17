# ABK Manager Android 应用 / ABK Manager Android Application

Relevant source files

  * [app/build.gradle.kts](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/app/build.gradle.kts>)
  * [app/src/main/java/com/abk/kernel/AbkApplication.kt](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/app/src/main/java/com/abk/kernel/AbkApplication.kt>)
  * [app/src/main/java/com/abk/kernel/MainActivity.kt](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/app/src/main/java/com/abk/kernel/MainActivity.kt>)
  * [app_dev/build.gradle.kts](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/app_dev/build.gradle.kts>)
  * [build.gradle.kts](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/build.gradle.kts>)
  * [gradle/libs.versions.toml](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/gradle/libs.versions.toml>)

## 中文

ABK Manager 是 AnyBase Kernel 项目的 Android 端核心组件。它不仅是一个简单的内核管理工具，更是一个集成了 GitHub CI/CD 控制、远程构建调度、自动化制品下载以及本地内核刷写功能的综合平台。该应用旨在简化用户定制 GKI 内核的复杂流程，将原本需要在电脑端完成的源码分叉（Fork）、配置修改和构建触发工作转移至移动端。

### 核心职责

  1. **GitHub 仓库管理** ：通过 OAuth 设备流集成，管理用户的 GitHub 分叉仓库。
  2. **构建调度** ：配置构建参数并远程触发 GitHub Actions 流水线。
  3. **实时监控** ：通过后台服务监控 CI 构建进度并推送通知。
  4. **本地操作** ：利用 Root 权限执行内核刷写、模块管理及内核原生接口通信。

### 模块概览

  * **[应用架构与构建系统 / App Architecture & Build System](<4.1-app-architecture-and-build-system.md>)**：基于 Gradle 的多模块设置，集成了 Kotlin Compose、NDK/CMake 原生代码构建以及自动化的签名流水线。
  * **[ViewModel 与状态管理 / ViewModel & State Management](<4.2-viewmodel-viewmodel-and-state-management.md>)**：核心业务逻辑层，通过 `MainViewModel` 管理从身份验证到构建队列的全局状态。
  * **[GitHub 集成层 / GitHub Integration Layer](<4.3-github-github-integration-layer.md>)** ：负责与 GitHub API 通信，处理仓库分叉、工作流调度及制品元数据获取。
  * **[UI 页面与导航 / UI Screens & Navigation](<4.4-ui-ui-screens-and-navigation.md>)**：采用 Material 3 响应式设计，提供从构建配置到刷写监控的直观交互界面。
  * **[Root 与内核原生接口 / Root & Kernel Native Interface](<4.5-root-root-and-kernel-native-interface.md>)**：底层的“桥梁”，负责执行 shell 命令、分区刷写以及通过 JNI 与内核 ioctl 接口通信。
  * **[制品下载与刷写流水线 / Artifact Download & Flash Pipeline](<4.6-artifact-download-and-flash-pipeline.md>)**：自动化处理从 GitHub 下载 ZIP 包、解压、校验并调用 AnyKernel3 进行刷写的全过程。

* * *

## English

The ABK Manager is the central Android-based component of the AnyBase Kernel project. It serves as a comprehensive platform integrating GitHub CI/CD control, remote build dispatching, automated artifact downloading, and on-device kernel flashing. The application is designed to simplify the complex process of customizing GKI kernels by moving source forking, configuration adjustment, and build triggering from the PC to the mobile device.

### Core Responsibilities

  1. **GitHub Repository Management** : Manages user-specific GitHub forks via OAuth Device Flow integration.
  2. **Build Dispatching** : Configures build parameters and remotely triggers GitHub Actions pipelines.
  3. **Real-time Monitoring** : Monitors CI build progress via background services and delivers status notifications.
  4. **On-device Operations** : Utilizes Root privileges for kernel flashing, module management, and communication with kernel native interfaces.

### Modules Overview

  * **[应用架构与构建系统 / App Architecture & Build System](<4.1-app-architecture-and-build-system.md>)**: A Gradle-based multi-module setup integrating Kotlin Compose, NDK/CMake native code builds, and automated signing pipelines.
  * **[ViewModel 与状态管理 / ViewModel & State Management](<4.2-viewmodel-viewmodel-and-state-management.md>)**: The core business logic layer, where `MainViewModel` manages global states ranging from authentication to build queues.
  * **[GitHub 集成层 / GitHub Integration Layer](<4.3-github-github-integration-layer.md>)** : Handles communication with the GitHub API, managing repository forks, workflow dispatching, and artifact metadata retrieval.
  * **[UI 页面与导航 / UI Screens & Navigation](<4.4-ui-ui-screens-and-navigation.md>)**: Utilizes Material 3 Expressive design to provide intuitive interfaces for build configuration and flashing monitoring.
  * **[Root 与内核原生接口 / Root & Kernel Native Interface](<4.5-root-root-and-kernel-native-interface.md>)**: The underlying "bridge" responsible for shell command execution, partition flashing, and JNI communication with kernel ioctl interfaces.
  * **[制品下载与刷写流水线 / Artifact Download & Flash Pipeline](<4.6-artifact-download-and-flash-pipeline.md>)**: Automates the process of downloading ZIP packages from GitHub, unzipping, verifying, and invoking AnyKernel3 for flashing.

* * *

### 系统架构关联 / System Architecture Association

该图展示了 ABK Manager 如何将用户操作映射到代码实体，并与外部 GitHub 基础设施及底层 Linux 内核进行交互。

The following diagram illustrates how ABK Manager maps user actions to code entities and interacts with external GitHub infrastructure and the underlying Linux kernel.

**ABK Manager 实体映射 / ABK Manager Entity Mapping**

_DeepWiki client-side-rendered block omitted in static export._

**Sources:**

  * [app/src/main/java/com/abk/kernel/MainActivity.kt#L102-L141](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/app/src/main/java/com/abk/kernel/MainActivity.kt#L102-L141>)
  * [app/src/main/java/com/abk/kernel/AbkApplication.kt#L7-L13](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/app/src/main/java/com/abk/kernel/AbkApplication.kt#L7-L13>)
  * [app/build.gradle.kts#L39-L43](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/app/build.gradle.kts#L39-L43>)

* * *

### 关键组件对比 / Key Component Comparison

组件 / Component| 核心类 / Core Classes| 职责 / Responsibility
---|---|---
**构建管理 / Build Management**| `MainViewModel`, `GitHubRepository`| 处理 GitHub 授权、触发构建、管理构建计划。 / Handles GitHub Auth, triggers builds, manages build plans.
**内核操作 / Kernel Ops**| `RootUtils`, `AbkKsuNative`| 执行 Root 命令、刷写镜像、与内核驱动通信。 / Executes Root commands, flashes images, communicates with kernel drivers.
**下载流水线 / Download Pipeline**| `DownloadUtils`, `Artifact`| 下载、校验并解压 GitHub Actions 生成的制品。 / Downloads, verifies, and extracts artifacts from GitHub Actions.
**UI 框架 / UI Framework**| `MainActivity`, `AbkTheme`| 提供基于 Material 3 的响应式用户界面。 / Provides a Material 3 based responsive user interface.

**Sources:**

  * [app/src/main/java/com/abk/kernel/MainActivity.kt#L103-L104](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/app/src/main/java/com/abk/kernel/MainActivity.kt#L103-L104>)
  * [app/build.gradle.kts#L118-L128](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/app/build.gradle.kts#L118-L128>)
  * [app/src/main/java/com/abk/kernel/AbkApplication.kt#L10-L11](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/app/src/main/java/com/abk/kernel/AbkApplication.kt#L10-L11>)

* * *

### 进一步阅读 / Further Reading

请访问以下子页面以获取详细的技术实现文档： Please visit the following child pages for detailed technical implementation documentation:

  * **[应用架构与构建系统 / App Architecture & Build System](<4.1-app-architecture-and-build-system.md>)**: 深入了解 Gradle 配置、BuildConfig 字段及 NDK 集成。 / Deep dive into Gradle configs, BuildConfig fields, and NDK integration.
  * **[ViewModel 与状态管理 / ViewModel & State Management](<4.2-viewmodel-viewmodel-and-state-management.md>)**: 探索应用的状态机和后台服务逻辑。 / Explore the app's state machine and background service logic.
  * **[GitHub 集成层 / GitHub Integration Layer](<4.3-github-github-integration-layer.md>)** : 详细了解 GitHub API 调用和 OAuth 流程。 / Detailed view of GitHub API calls and OAuth flows.
  * **[UI 页面与导航 / UI Screens & Navigation](<4.4-ui-ui-screens-and-navigation.md>)**: UI 组件树和导航逻辑。 / UI component tree and navigation logic.
  * **[Root 与内核原生接口 / Root & Kernel Native Interface](<4.5-root-root-and-kernel-native-interface.md>)**: 底层刷写和 JNI 通信细节。 / Low-level flashing and JNI communication details.
  * **[制品下载与刷写流水线 / Artifact Download & Flash Pipeline](<4.6-artifact-download-and-flash-pipeline.md>)**: 自动刷写逻辑和安全校验。 / Automated flashing logic and safety verification.
