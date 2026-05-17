# 测试与质量保证 / Testing & Quality Assurance

Relevant source files

  * [.dockerignore](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/.dockerignore>)
  * [.github/workflows/pr-check.yml](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/.github/workflows/pr-check.yml>)
  * [.github/workflows/unit-tests.yml](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/.github/workflows/unit-tests.yml>)
  * [Dockerfile.test](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/Dockerfile.test>)
  * [app/src/test/java/com/abk/kernel/data/model/KernelSupportTest.kt](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/app/src/test/java/com/abk/kernel/data/model/KernelSupportTest.kt>)
  * [app/src/test/java/com/abk/kernel/data/repository/GitHubRepositoryParsingTest.kt](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/app/src/test/java/com/abk/kernel/data/repository/GitHubRepositoryParsingTest.kt>)
  * [app/src/test/java/com/abk/kernel/utils/DownloadAndProgressUtilsTest.kt](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/app/src/test/java/com/abk/kernel/utils/DownloadAndProgressUtilsTest.kt>)
  * [app/src/test/java/com/abk/kernel/viewmodel/BuildPlanLogicTest.kt](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/app/src/test/java/com/abk/kernel/viewmodel/BuildPlanLogicTest.kt>)
  * [docker-compose.yml](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/docker-compose.yml>)

## 中文

ABK 项目通过自动化测试流水线和容器化环境确保内核构建逻辑与 Android 管理器应用的稳定性。测试体系主要分为两部分：针对管理器业务逻辑的 **JVM 单元测试** ，以及基于 GitHub Actions 的 **CI 持续集成校验** 。

### 测试架构概览

ABK 采用容器化测试方案，通过 Docker 统一本地开发环境与云端 CI 环境。

  * **单元测试 (Unit Tests)** ：专注于 `app` 模块中的核心算法，如构建计划的序列化、内核版本推荐算法、GitHub API 响应解析以及构建进度计算。
  * **Docker 容器化** ：使用 `Dockerfile.test` 定义了一个包含完整的 Android SDK、NDK 和 Gradle 环境的镜像，确保测试结果在不同机器上的一致性。
  * **PR 校验流** ：每当有新的 Pull Request 提交时，系统会自动触发 `pr-check.yml`，强制要求所有单元测试通过后方可合并代码。

### 核心测试逻辑

  1. **构建计划验证** ：验证 `KernelBuildConfig` 与 GitHub 工作流输入参数之间的转换逻辑 [app/src/test/java/com/abk/kernel/viewmodel/BuildPlanLogicTest.kt#L12-L128](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/app/src/test/java/com/abk/kernel/viewmodel/BuildPlanLogicTest.kt#L12-L128>)。
  2. **版本规范化** ：确保输入的内核版本和 Android 版本被正确限制在支持范围内 [app/src/test/java/com/abk/kernel/data/model/KernelSupportTest.kt#L10-L46](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/app/src/test/java/com/abk/kernel/data/model/KernelSupportTest.kt#L10-L46>)。
  3. **仓库解析** ：模拟 GitHub URL 解析和模块配置文件（`module.conf`）的读取逻辑 [app/src/test/java/com/abk/kernel/data/repository/GitHubRepositoryParsingTest.kt#L9-L114](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/app/src/test/java/com/abk/kernel/data/repository/GitHubRepositoryParsingTest.kt#L9-L114>)。

### 详细子页面

  * **[单元测试覆盖 / Unit Test Coverage](<6.1-yuan-unit-test-coverage.md>)** ：深入了解具体的测试类、覆盖的功能点以及如何编写新的测试用例。
  * **[CI 测试基础设施 / CI Test Infrastructure](<6.2-ci-ci-test-infrastructure.md>)** ：了解 Docker 配置、GitHub Actions 工作流以及测试环境的维护细节。

* * *

## English

The ABK project ensures the stability of kernel build logic and the Android manager application through automated test pipelines and containerized environments. The testing framework is divided into two main parts: **JVM Unit Tests** for manager business logic and **CI (Continuous Integration) Validation** based on GitHub Actions.

### Testing Architecture Overview

ABK employs a containerized testing approach to unify local development and cloud CI environments via Docker.

  * **Unit Tests** : Focus on core algorithms within the `app` module, such as build plan serialization, kernel version recommendation logic, GitHub API response parsing, and build progress calculation.
  * **Docker Containerization** : Uses `Dockerfile.test` to define an image containing the full Android SDK, NDK, and Gradle environment, ensuring consistent test results across different machines.
  * **PR Validation Flow** : Whenever a new Pull Request is submitted, the `pr-check.yml` workflow is automatically triggered, requiring all unit tests to pass before code can be merged.

### Core Testing Logic

  1. **Build Plan Validation** : Verifies the transformation logic between `KernelBuildConfig` and GitHub workflow input parameters [app/src/test/java/com/abk/kernel/viewmodel/BuildPlanLogicTest.kt#L12-L128](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/app/src/test/java/com/abk/kernel/viewmodel/BuildPlanLogicTest.kt#L12-L128>)
  2. **Version Normalization** : Ensures that input kernel and Android versions are correctly coerced into supported ranges [app/src/test/java/com/abk/kernel/data/model/KernelSupportTest.kt#L10-L46](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/app/src/test/java/com/abk/kernel/data/model/KernelSupportTest.kt#L10-L46>)
  3. **Repository Parsing** : Simulates GitHub URL parsing and the reading logic for module configuration files (`module.conf`) [app/src/test/java/com/abk/kernel/data/repository/GitHubRepositoryParsingTest.kt#L9-L114](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/app/src/test/java/com/abk/kernel/data/repository/GitHubRepositoryParsingTest.kt#L9-L114>)

### Detailed Child Pages

  * **[单元测试覆盖 / Unit Test Coverage](<6.1-yuan-unit-test-coverage.md>)** : Deep dive into specific test classes, covered features, and how to write new test cases.
  * **[CI 测试基础设施 / CI Test Infrastructure](<6.2-ci-ci-test-infrastructure.md>)** : Details on Docker configurations, GitHub Actions workflows, and test environment maintenance.

* * *

### 测试系统与代码实体关联 / Test System to Code Entity Mapping

抽象测试领域 / Abstract Test Domain| 关键代码实体 / Key Code Entities| 验证文件 / Validation Files
---|---|---
**构建计划 / Build Planning**| `KernelBuildConfig`, `toInputMap()`| `BuildPlanLogicTest.kt`
**内核推荐 / Recommendation**| `KernelSupport.recommendedFromKernel()`| `KernelSupportTest.kt`
**GitHub 集成 / GitHub Integration**| `GitHubRepository`, `parseModuleCatalog()`| `GitHubRepositoryParsingTest.kt`
**环境模拟 / Env Simulation**| `Dockerfile.test`, `docker-compose.yml`| `.github/workflows/pr-check.yml`

**测试执行流程图 / Test Execution Flow**

_DeepWiki client-side-rendered block omitted in static export._

**Sources:**

  * Workflow logic: [.github/workflows/pr-check.yml#L1-L43](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/.github/workflows/pr-check.yml#L1-L43>) [.github/workflows/unit-tests.yml#L1-L24](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/.github/workflows/unit-tests.yml#L1-L24>)
  * Infrastructure: [Dockerfile.test#L1-L37](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/Dockerfile.test#L1-L37>) [docker-compose.yml#L1-L17](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/docker-compose.yml#L1-L17>)
  * Logic Validation: [app/src/test/java/com/abk/kernel/viewmodel/BuildPlanLogicTest.kt#L12-L128](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/app/src/test/java/com/abk/kernel/viewmodel/BuildPlanLogicTest.kt#L12-L128>) [app/src/test/java/com/abk/kernel/data/model/KernelSupportTest.kt#L10-L65](<https://github.com/xingguangcuican6666/ABK/blob/321e2c85/app/src/test/java/com/abk/kernel/data/model/KernelSupportTest.kt#L10-L65>)
