# FnDepot 应用源 · Hermes Studio / Ekko Studio / 抖音 SparkFlow / Octop / FluxDown

符合 [FnDepot 外部应用源 V2 规范](https://github.com/EWEDLCM/FnDepot/blob/main/README.md) 的第三方应用源，
收录 **Hermes Studio**、**Ekko Studio**、**抖音 SparkFlow**、**Octop** 与 **FluxDown Server** 在 fnOS（飞牛）上的 FPK 安装包。

## 在客户端中添加本源

FnDepot 客户端版本需 **> 0.0.7**（V1 兼容正在逐步取消）。在本页右上角 **Code → Copy raw file content**，
或直接填仓库根地址：

```text
https://github.com/<你的用户名>/FnDepot
```

客户端会自动读取默认分支根目录下名为 `fnpack.json` 的文件（**文件名大小写必须完全一致**，客户端不探测其他索引名）。

## 收录内容

| 应用 | appname | 架构 | 打包者 | 上游 |
|---|---|---|---|---|
| Hermes Studio | `hermes-studio` | x86 | [veenyi](https://github.com/veenyi/Fnos-Hermes-Studio) | [EKKOLearnAI/hermes-studio](https://github.com/EKKOLearnAI/hermes-studio) |
| Ekko Studio | `ekko-studio` | x86 | [JaxSupero](https://github.com/JaxSupero/ekko-studio-fpk) | [EKKOLearnAI/ekko-studio](https://github.com/EKKOLearnAI/ekko-studio) |
| 抖音 SparkFlow | `douyin_sparkflow` | x86 | [JaxSupero](https://github.com/JaxSupero/douyin-sparkflow-fpk) | [halfwaystudent/douyin-sparkflow](https://github.com/halfwaystudent/douyin-sparkflow) |
| Octop（Docker 版） | `octop` | all（容器按本机架构拉镜像） | [TencentCloud](https://github.com/TencentCloud/Octop) | 同左（官方自打包） |
| Octop 本地版 | `octop-native` | x86 + arm64 | [TencentCloud](https://github.com/TencentCloud/Octop) | 同左（官方自打包） |
| FluxDown Server | `fluxdown` | x86 | [zerx-lab](https://github.com/zerx-lab/FluxDown) | [zerx-lab/FluxDown](https://github.com/zerx-lab/FluxDown) |

Octop 的上游一个 Release 里挂三个 FPK（`Octop-fnos-docker-*`、`Octop-fnos-native-*`、
`Octop-fnos-native-arm64-*`），因此拆成两个 appname 收录，本地版一个 appname 下同时给
`packages.x86` 与 `packages.arm`。注意 `Octop-fnos-native-arm64-…` 也包含 `fnos-native-`，
`APP_SPECS` 里 x86 的 `pattern` 用了负向前查 `-fnos-native-(?!arm64)` 排掉 arm64 包。

Octop 的 tag 形如 `v1.0.3b1`，`b1` 前没有连字符，不是合法 SemVer，过不了索引的版本号校验；
`norm_version` 会把它规范化成 `1.0.3-b1` 作为 `releases` 的键（下载地址、size、sha256 不变）。

本仓库不托管任何 FPK 文件，只提供索引。安装包直接从各自的 GitHub Releases 下载，
因此包体（Hermes Studio 约 330MB/版本、Ekko Studio 约 258MiB/版本、抖音 SparkFlow 约 711MB/版本、FluxDown 约 36MB/版本）不会占本仓库空间。

### 新增收录一个应用

1. 在 `gen_fnpack.py` 的 `APP_SPECS` 里追加一项（appname 必须等于 FPK manifest 的 `appname`，
   大小写敏感；`arch_key` 填 `all`/`x86`/`arm`；一个 Release 挂多个架构的 FPK 时用
   `arch_assets` 给每个架构指定文件名 `pattern`）；
2. 把新的 appname 加进 `.github/workflows/sync-upstream.yml` 合规校验里的 `KNOWN` 集合；
3. 重新生成并提交索引：`python3 gen_fnpack.py --verify --owner <你的用户名>`。

`gen_fnpack.py`、`nas_sync.py`、`verify_schedule.py` 与 Actions 合规校验都从 `APP_SPECS`
读取清单，不需要逐个函数改。

### 关于架构

veenyi 的每个 Release 只发布**一个** FPK，文件名不带架构后缀；其 README 说明原生
`node-pty` 模块绑定 **Linux x64 / Node 24 ABI**，打包脚本中也没有 arm 构建逻辑。

因此本源的 `platform` 声明为 `["x86"]`，安装包放在 `packages.all`（V2 中作为通用回退包）。
这与上游 manifest 里的 `platform = all` 存在**有意差异**，目的是避免 arm64 设备
装得上却启动失败。若上游后续提供 arm 构建，将在此处补充对应的 `packages.arm`。

抖音 SparkFlow 的 FPK 也只出 x86_64（manifest `platform = x86`，包内是 x86-64 ELF），
因此其 `platform` 为 `["x86"]`、安装包放在 `packages.x86`。这与上游 manifest 一致，无有意偏离。

Ekko Studio 的 FPK 也仅支持 x86_64，使用 `platform = ["x86"]` 与 `packages.x86`；最低 fnOS 版本为 `0.9.27`。
它内置匹配 Web 产物的 Node.js 运行时，但 Hermes Agent 由原版 Studio 的 Agent / Runtime 管理界面安装和更新，
首次获取 Agent / Runtime 需要联网。默认 Web 端口为 `8648`；首次登录后应立即修改默认密码，
升级默认保留配置、凭据及已下载运行时。上游采用 Business Source License 1.1，第三方打包不授予额外商用权。

FluxDown 官方同时发布 `fnos-x64.fpk` 与 `fnos-arm64.fpk`；本源按要求**只收录 x86**，
使用 `platform = ["x86"]`、`packages.x86`，资产正则严格匹配 `-fnos-x64.fpk`，不会把 ARM 包混入索引。
FPK 的 `appname` 为 `fluxdown`，默认端口 `17800`，以 `package` 用户运行；首次启动会在应用共享目录生成
`FluxDown-setup-code.txt`，完成初始化后设置访问密钥。上游采用 AGPL-3.0，并提供可选的匿名统计与 CDN 测速网络，
安装和对外开放前请先阅读官方隐私说明。

## fnpack.json 为什么是自动生成的

veenyi/Fnos-Hermes-Studio 配置了 `auto-update.yml`，**每天自动发版**；JaxSupero/douyin-sparkflow-fpk
则在检测到上游新 commit 时自动递增版本并重新构建；FluxDown 官方 Releases 同时发布稳定版与候选版，并提供
x86 与 ARM 两种 fnOS FPK。由于 FnDepot 客户端在 `sha256` 存在时会**强制校验**，手动维护的索引必然在数天内失效。

本仓库的 `fnpack.json` 由 `gen_fnpack.py` 生成，并由 NAS 侧每 5 分钟同步一次（Actions 为备用）：

```bash
python3 gen_fnpack.py --verify        # 生成 + 联网校验
python3 gen_fnpack.py --verify --deep # 额外实际下载核对 sha256（较慢）
```

脚本的行为要点：

- 逐个应用（`gen_fnpack.APP_SPECS`）从各自的 GitHub Releases API 抓取最近版本，各保留最近 10 个
- **跳过没有 sha256 digest 的 Release** —— 填入错误的哈希比不填更危险
- 校验分类白名单、架构键白名单、版本号可比较性、`size` 为整数等规范要求
- 若 `source_info.name` / `author` 中出现 "FnDepot" 字样会**直接报错**（规范明令禁止，避免与官方混淆）
- **同 tag 重传检测**：与已发布的 `fnpack.json` 比对，同一版本号下 `size` / `sha256` 变化会显式告警

源作者用户名通过 `FNDEPOT_OWNER` 环境变量注入，CI 中由 `${{ github.repository_owner }}` 提供，
本地可用 `--owner` 覆盖。

## 「下载大小不完整」故障与对策

真实遇到过一次的错误：

```text
[App] 下载安装包失败: Hermes Studio | 应用=hermes-studio | 原因=下载大小不完整: expected=343501170 actual=343503444
```

**成因**：veenyi 在**同一个 tag（`v0.7.25-1`）下重传了同名 FPK**。GitHub Release 的 tag 与版本号不变，
但资产字节数从 `343501170` 变成 `343503444`，sha256 也随之改变。索引仍写着旧的 `size`，
客户端下载完整后按旧 `size` 判定，直接拒绝安装。

值得注意的是，重传也可能让**索引里的 size 偏大**——若索引先于 CDN 刷新就收录了 API 元数据，
用户会看到 expected 大于 actual。因此两边都必须防。

对策分三层：

1. **Content-Length 对账**：写盘前用 HEAD 跟随 302 取 `Content-Length`，与 API 的 `size` 反复核对
   （5 次重试、间隔 5 秒）；不一致则跳过该版本，**宁可少收录一个版本，也不让用户装不上**。
   这是真正管用的那道闸门。
2. **静默期（`--settle`，默认 0）**：曾设成 20 分钟「等 CDN 刷新完再收录」，但上游一天重传 2~3 次，
   静默期反而常常错过最新版本、把过期窗口拖得更长，所以默认关掉（需要时用 `--settle N` 打开）。
3. **NAS 侧 5 分钟轮询**：GitHub Actions 的定时器在本仓库根本没被注册（见下节），
   因此真正的兜底是 NAS 上每 5 分钟跑一次的 `nas_sync.py`——它比对线上索引与上游产物，
   只在真的变化时才提交，把重传窗口压到 5 分钟以内。

```bash
python3 gen_fnpack.py --settle 0   # 关闭静默期（仅本地排障用）
```

每次运行会打印跳过原因，例如：

```text
[!] 上游同 tag 重传 0.7.25-1：size 343501170 → 343503444，sha256 ce62015f7646… → 9f44e3a1ef13…
[跳过] 0.7.26-1：资产 7 分钟前刚被替换，等待 20 分钟静默期
```

## 定时任务不触发？（踩过的坑）

上线当天遇到的现象：**`sync-upstream.yml` 一次定时运行都没有**，但手动 `workflow_dispatch` 跑得好好的。

排查结论：**`schedule` 从未被 GitHub 注册过**。判据不是 API 里的 `state` —— 它一直是 `active`，
而 `active` 只表示"没有被手动停用"，**不代表定时已生效**。真正的判据是：

```text
GET /repos/{owner}/{repo}/actions/runs?event=schedule   →  total_count = 0
```

当时的实测证据链：

| 检查项 | 结果 |
|---|---|
| 文件位置 `.github/workflows/sync-upstream.yml` | ✅ 正确 |
| 默认分支 `main` | ✅ 正确 |
| 文件字节（无 BOM / 无 CRLF / 无控制字符） | ✅ 干净 |
| 本地与远端 md5 | ✅ 完全一致 |
| 工作流 `state` | `active` |
| Actions 平台状态 | All Systems Operational |
| `event=schedule` 运行数 | ❌ **0**（16 个档位全数错过） |

**处置办法**（GitHub 文档：*改动 cron 表达式的那次提交会（重新）激活定时工作流*）：

1. 在网页上编辑 `.github/workflows/sync-upstream.yml`，**改一下 cron 的分钟数**（换个值即可）并提交；
2. 或到 Actions → 该工作流 → ⋯ → **Disable workflow**，再 **Enable workflow**；
3. 之后确认下一个档位真的触发了。

**自查脚本**（同时检查"定时是否注册"和"索引是否过期"）：

```bash
python3 verify_schedule.py
```

另外要知道 GitHub 定时的两个固有局限，别指望它像 cron 那样准：

- **尽力而为**：负载高时排队、延迟甚至丢弃，整点前后尤其明显（所以示例避开整点）；
- **公库 60 天无活动会被自动停用**：源仓库只有工作流自己在提交，若上游长期不发版，
  定时可能被 GitHub 停掉，需要重新激活。

## NAS 侧兜底同步（当前的主用通路）

因为 `schedule` 始终没被注册，现在不能只靠 Actions。已由一台常开的 NAS 每 5 分钟执行
`nas_sync.py`：

```bash
python3 nas_sync.py --dry-run      # 只看差异，不写 GitHub、不需要 token
python3 nas_sync.py --check-token  # 验证 PAT 有效性与权限
python3 nas_sync.py --verbose      # 正常同步，并打印判断过程
```

推送按可用性自动选通道：

| 通道 | 前提 | 说明 |
|---|---|---|
| Contents API | 仓库根目录放 `.gh_token`（fine-grained PAT，Contents: Read and write，chmod 600） | 首选，最稳 |
| 浏览器网页提交 | 宿主机 Chrome 开着，CDP 在 `127.0.0.1:16003` | 无 PAT 时的兜底，走用户真实登录会话 |
| 都不可用 | — | 静默退出（不刷失败告警），等下一轮 |

浏览器通道的**关键实测结论**（踩了一整轮坑，别再重走）：

- ✅ 用浏览器的**默认 context**（即用户自己的登录会话）：能直连 github.com，表单提交正常；
- ❌ 不要用「新建带代理的 context + 从默认 context 读 cookie 注入」：GET 认得出登录态，
  但 **POST 一律被 CSRF 拒掉**，页面回 `You signed in with another tab or window`。
  已排除 `__Host-` 前缀 cookie 被拒的可能（注入后回读是存在的），本质是两套会话互斥。
- ❌ 判定上传页「文件传完没有」**不能**看 `.js-upload-meter-filename`：GitHub 的进度条是
  **一个文件传完就把它从列表里移走**，全部传完后该列表就是空的（照它判断必然误判成超时）。
  正确判据是三条同时成立：提交表单出现 ＋ 正文里能看到全部目标文件名 ＋ 提交按钮可点。

## 目录结构

```text
FnDepot/
├── fnpack.json                          # 应用源索引（自动生成，勿手工编辑）
├── gen_fnpack.py                        # 生成 + 校验脚本（APP_SPECS 是收录清单的唯一来源）
├── nas_sync.py                          # NAS 侧兜底同步（每 5 分钟，主用通路）
├── verify_schedule.py                   # 自查：定时是否注册 + 索引是否过期
├── verify_remote.py                     # 自查：远端与本地是否逐字节一致
├── gh_upload.py                         # 无 PAT 时用浏览器提交（--ctx default）
└── .github/workflows/sync-upstream.yml  # 备用通路（本仓库的 schedule 未被注册）
```

## 规范遵循说明

- `schema_version` 为字符串 `"2"`
- `apps` 的键（`hermes-studio`、`ekko-studio`、`douyin_sparkflow`、`octop`、`octop-native`、`fluxdown`）与各自 FPK manifest 中的 `appname` 完全一致（区分大小写）
- FluxDown Server 只收录官方 x86_64 FPK：`platform = ["x86"]`、默认端口 17800、以 package 用户运行；首次启动需在共享目录取得初始化码并设置访问密钥
- Ekko Studio 仅支持 x86，默认端口 8648，最低 fnOS 版本 0.9.27；其 Agent / Runtime 由原版 Studio 管理，首次下载需要联网
- `categories` 取自九个固定分类，且不超过两个
- 每个安装包均提供 `download_url`、`size`（字节整数）与 `sha256`
- `source_info` 未使用 "FnDepot" 作为源名或作者名；`maintainer` 与 `distributor` 分别标注上游开发者与打包者

## 免责声明

本源由用户自行添加，仅在用户本地客户端中生效。FnDepot 官方不审核、不担保外部源中
应用代码、安装包的安全性或稳定性。

FluxDown Server FPK 由上游 zerx-lab 官方构建，仅收录 x86_64 版本，以 `package` 身份运行，默认端口 17800；
上游采用 AGPL-3.0，首次启动需设置访问密钥，并可能按官方设置发送匿名安装/活跃统计和 CDN 测速数据。
请在可信网络完成初始化，安装前自行阅读官方隐私说明并评估风险。

Hermes Studio FPK 由第三方打包，以 `package` 身份（系统用户 `hermes-studio`）运行；
Ekko Studio FPK 同样由第三方打包，以 `package` 身份运行，仅支持 x86_64，默认端口 8648，
首次登录后请修改默认密码，未改密前不要开放公网访问。其上游采用 Business Source License 1.1，
本打包不授予额外商用权。
抖音 SparkFlow FPK 同样由第三方打包，以 `package` 身份（系统用户 `douyin_sparkflow`）运行，
其上游采用 PolyForm Noncommercial 1.0.0 许可（仅限非商业用途），与抖音官方无任何关联。
安装前请自行评估，并仅从你信任的来源获取安装包。
