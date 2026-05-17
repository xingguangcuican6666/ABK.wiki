# Web 仪表盘 / Web Dashboard

Relevant source files

  * [.gitignore](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/.gitignore>)
  * [data/announcement.json](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/data/announcement.json>)
  * [web/guide.html](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/web/guide.html>)
  * [web/index.html](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/web/index.html>)
  * [web/js/announcement.js](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/web/js/announcement.js>)
  * [web/js/back-to-top.js](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/web/js/back-to-top.js>)
  * [web/js/config.js](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/web/js/config.js>)
  * [web/js/main.js](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/web/js/main.js>)
  * [web/js/modal.js](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/web/js/modal.js>)
  * [web/js/render.js](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/web/js/render.js>)
  * [web/js/search.js](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/web/js/search.js>)
  * [web/js/theme.js](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/web/js/theme.js>)
  * [web/scss/_layout.scss](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/web/scss/_layout.scss>)
  * [web/scss/_table.scss](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/web/scss/_table.scss>)

## 中文

ABK 项目包含一个位于 `web/` 目录下的静态 Web 前端。该仪表盘主要用于展示 Android 通用内核镜像（GKI）的版本追踪数据，并为用户提供项目使用指南。它通过 GitHub Actions 自动更新，确保展示的内核子版本（Sublevel）与官方 AOSP 仓库同步。

### 核心功能

  * **版本追踪仪表盘** ：通过交互式表格展示不同 Android 版本（12-16）与内核版本（5.10-6.12）的组合。
  * **GKI 数据展示** ：展示每个版本的发布日期、内核版本号、以及是否兼容 SUSFS。
  * **新手指南** ：提供详细的 `guide.html`，指导用户如何 Fork 仓库并使用 GitHub Actions 构建自定义内核。
  * **公告系统** ：通过 `announcement.json` 推送项目更新和重要通知。

### 模块概览

Web 仪表盘采用模块化的 JavaScript 架构和 SCSS 样式系统：

  1. **数据层** ：由 `web/js/config.js` 定义支持的 Android/Kernel 矩阵，并从 `web/data/`（部署时从根目录 `data/` 拷贝）加载 JSON 数据。
  2. **表现层** ：使用 SCSS 构建响应式布局，支持深色/浅色模式切换。
  3. **交互层** ：包括搜索功能、时间转换工具（用于内核版本号计算）以及公告弹窗。

* * *

## English

The ABK project includes a static web frontend located in the `web/` directory. This dashboard is primarily used to display version tracking data for Android Generic Kernel Images (GKI) and provide users with a project guide. It is updated automatically via GitHub Actions to ensure the displayed kernel sublevels are synchronized with the official AOSP repositories.

### Core Features

  * **Version Tracking Dashboard** : Displays combinations of Android versions (12-16) and kernel versions (5.10-6.12) via interactive tables.
  * **GKI Data Visualization** : Shows release dates, kernel version strings, and SUSFS compatibility for each entry.
  * **Beginner's Guide** : Provides a detailed `guide.html` to walk users through forking the repository and building custom kernels using GitHub Actions.
  * **Announcement System** : Pushes project updates and important notifications via `announcement.json`.

### Module Overview

The Web Dashboard utilizes a modular JavaScript architecture and an SCSS styling system:

  1. **Data Layer** : Defines the supported Android/Kernel matrix in `web/js/config.js` and loads JSON data from `web/data/` (copied from the root `data/` at deployment).
  2. **Presentation Layer** : Uses SCSS to build a responsive layout with support for dark/light mode toggling.
  3. **Interaction Layer** : Includes search functionality, a time converter tool (for kernel versioning), and announcement modals.

* * *

### 系统组件关联 / System Component Association

下面的图表展示了 Web 前端各模块如何协作处理数据并呈现给用户。 The diagram below illustrates how web frontend modules collaborate to process data and present it to the user.

**Web 模块交互 / Web Module Interaction**

_DeepWiki client-side-rendered block omitted in static export._

**Sources:** [web/js/main.js#L1-L28](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/web/js/main.js#L1-L28>) [web/js/config.js#L6-L12](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/web/js/config.js#L6-L12>) [web/js/render.js#L12-L29](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/web/js/render.js#L12-L29>)

* * *

### 详细子页面 / Detailed Child Pages

有关 Web 系统的具体实现，请参阅以下子页面： For specific implementation details of the Web system, please refer to the following child pages:

#### 1\. [仪表盘结构与 JavaScript 模块 / Dashboard Structure & JavaScript Modules](<5.1-javascript-dashboard-structure-and-javascript-modules.md>)

介绍了 `index.html` 的结构以及各 JS 模块的职责，包括数据抓取、多语言支持（i18n）、搜索逻辑和公告渲染。 Covers the structure of `index.html` and the responsibilities of each JS module, including data fetching, i18n support, search logic, and announcement rendering.

  * **关键文件 / Key Files** : `web/js/main.js`, `web/js/render.js`, `web/js/announcement.js`, `web/js/i18n.js`.

#### 2\. [SCSS 样式系统 / SCSS Styling System](<5.2-scss-scss-styling-system.md>)

深入探讨了基于 SCSS 的样式架构，包括响应式设计（Mixins）、主题变量定义、以及卡片和表格的动画效果。 Deep dives into the SCSS-based styling architecture, including responsive design (Mixins), theme variable definitions, and animation effects for cards and tables.

  * **关键文件 / Key Files** : `web/scss/main.scss`, `web/scss/_layout.scss`, `web/scss/_table.scss`, `web/scss/_mixins.scss`.

* * *

### 数据流与配置 / Data Flow & Configuration

Web 仪表盘通过 `DATA_FILES` 配置数组动态加载内核数据。 The Web dashboard dynamically loads kernel data through the `DATA_FILES` configuration array.

配置项 / Config Key| 说明 / Description| 对应代码 / Code Reference
---|---|---
`DATA_FILES`| 定义要加载的 Android/内核 版本对 / Defines Android/Kernel pairs to load| [web/js/config.js#L6-L12](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/web/js/config.js#L6-L12>)
`SUSFS_COMPAT_MIN`| 定义各内核版本支持 SUSFS 的最小子版本号 / Min sublevel for SUSFS support| [web/js/config.js#L18-L24](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/web/js/config.js#L18-L24>)
`fetchJsonFresh`| 带有时间戳缓存清除的 JSON 获取工具 / JSON fetcher with timestamp cache busting| [web/js/main.js#L52-L57](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/web/js/main.js#L52-L57>)

**公告数据结构 / Announcement Data Structure**

_DeepWiki client-side-rendered block omitted in static export._

**Sources:** [data/announcement.json#L1-L56](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/data/announcement.json#L1-L56>) [web/js/announcement.js#L147-L157](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/web/js/announcement.js#L147-L157>)
