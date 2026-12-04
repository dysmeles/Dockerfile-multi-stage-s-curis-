# 面向 Node.js 的安全多阶段 Dockerfile

**先试用，再安装。** 只需点一下，无需安装任何东西：GitHub 会构建三个镜像并显示真实数据。

[🇬🇧 English](../../README.md) · [🇨🇳 中文](README.zh.md) · [🇪🇸 Español](README.es.md) · [🇮🇳 हिन्दी](README.hi.md) · [🇧🇷 Português](README.pt.md) · [🇷🇺 Русский](README.ru.md) · [🇯🇵 日本語](README.ja.md) · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md) · [🇰🇷 한국어](README.ko.md)

> 仅[英文版](../../README.md)具有权威性。

## 1. 试用（30 秒，无需安装）

1. 打开本仓库的 **Actions** 标签页。
2. 在左侧列表中选择 **launchtest**。
3. 点击 **Run workflow**，打开运行完成的记录并查看 **Summary**。

你也可以在任意 issue 下评论 `/launchtest`（仅限仓库所有者、成员和协作者）。

### 结果（2026 年 12 月 4 日的真实运行）

| 镜像 | 大小 | 运行身份 | 内含 npm |
|---|---:|---:|:---:|
| 经典单阶段，`node:26` | 426 MB | root（UID 0） | 是 |
| 单阶段，`node:26-alpine` | 61 MB | root（UID 0） | 是 |
| **本仓库** | **60 MB** | **非特权用户（UID 1001）** | **否** |

- **体积：** 相比经典镜像节省 366 MB（85%）。相比单阶段 Alpine 仅少约 1 MB：真正缩小镜像的是 Alpine，而不是多阶段构建。
- **安全：** 进程不以 root 运行，已移除包管理器，已禁用安装脚本，并由 `tini` 处理信号。
- 每次运行都会重新测量；你的数字可能略有不同。

## 2. 安装与使用

需要安装 Docker。

```sh
git clone https://github.com/dysmeles/Dockerfile-multi-stage-s-curis-.git
cd Dockerfile-multi-stage-s-curis-
docker build -t node-health-app .
docker run --rm -p 3000:3000 node-health-app
```

示例应用在 `http://localhost:3000/health` 响应。要用于你自己的应用，请替换 `src/server.js` 和 `package.json` 中的 `build` 脚本。

## 3. 内容

| 阶段 | 作用 |
|---|---|
| `deps` | 只安装生产依赖，禁用脚本 |
| `build` | 安装开发依赖并构建到 `dist/` |
| `runtime` | 复制构建结果，移除 npm 和 yarn，以用户 `nodejs` 运行 |

## 4. 局限

- 示例应用刻意做得很小；真实应用会更大。
- 这能降低风险，但不能保证安全：请扫描最终镜像并及时更新基础镜像。
- 安全问题：见 [SECURITY.md](../../SECURITY.md)。

## 许可证

[PolyForm Strict 1.0.0](../../LICENSE)：个人和非商业用途免费。**禁止分发，禁止修改或创作衍生作品。** 商业使用需向作者单独获取许可：请提交 issue。

注意：GitHub 的服务条款允许任何人 fork 公开仓库；许可证仍适用于 fork 的使用方式。
