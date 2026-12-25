# 2048 — 精致质感版（Web / Android）

[![Release](https://img.shields.io/github/v/release/TDDZ-create/2048-game?style=flat-square&color=4D9BFF)](https://github.com/TDDZ-create/2048-game/releases/latest)
[![Build APK](https://img.shields.io/github/actions/workflow/status/TDDZ-create/2048-game/release-apk.yml?style=flat-square&label=APK%20Build)](https://github.com/TDDZ-create/2048-game/actions)
[![License](https://img.shields.io/badge/license-MIT-green?style=flat-square)](#许可)

一款专为移动端打磨的**完全离线** 2048 益智游戏（纯前端零框架 + Capacitor Android 打包）。  
主打**精致视觉层次、顺滑物理手感、6 套高定主题与一主题一首无缝循环氛围配乐**，并集成 GitHub Actions 云端签名打包与 App 内更新检测。

---

## ✨ 核心特性

### 🎨 6 套高定视觉主题 × 6 首专属无缝配乐
切换主题时，界面色彩与背景配乐通过双轨交叉淡入淡出丝滑过渡；所有配乐均经过统一响度标准化（`-18 LUFS`）与 **5 秒等功率首尾叠化**，配合 Web Audio 采样级循环，听不出曲终接缝。

| 主题 | 视觉风格 | 专属氛围配乐（离线 Ogg） |
| :--- | :--- | :--- |
| **暖阳陶土（默认）** | 温润奶油纸底 · 焦糖与陶土暖渐变 | 午后暖钢琴 & 原声拨弦 |
| **反重力极光** | 深空极夜玻璃 · 蓝紫青极光发光描边 | 失重科技感微电子氛围 |
| **樱花柔粉** | 雾感淡樱 · 蜜桃与玫瑰莓果渐变 | 唯美八音盒 & 轻盈竖琴 |
| **青瓷茶韵** | 宣纸月白 · 宋瓷天青与鎏金高阶 | 清冷留白竹笛国风 |
| **梦核午夜** | 幽暗靛紫 · 褪色琥珀与复古霓虹 | 缓慢多层次梦核氛围 |
| **雪松森林** | 沉静墨绿松林 · 苔藓与暖砂金 | 雨后静谧林间低音 |

### 🖐 顺滑手感与视听细节
- **GPU 弹性动效**：基于 `transform: translate3d` 的 115ms 弹簧滑动曲线，被合并方块平滑滑入目标格融合，高阶方块（`1024 / 2048 / 4096+`）带动态流光与呼吸光效。
- **方向性碰壁回弹**：向无法移动的方向滑动时，棋盘顺势轻推回弹并伴随柔和木质叩击声与微震。
- **同调五声音阶音效**：基于 Web Audio API 实时合成的 A 小调 / C 大调五声音阶木琴与水晶泛音，随合并数字与连击数递进升调，与背景配乐天然和谐共鸣。
- **微光粒子 & 庆祝礼花**：大额合并与连击触发主题色微光粒子；首次合出 2048 或打破历史最高分触发全屏彩带。
- **原生细腻震动**：通过 Capacitor Haptics 区分滑动、合并、连击、碰壁四种触感反馈。

### 🧩 实用功能
- **三档棋盘模式**：`4×4 经典` / `5×5 进阶` / `6×6 挑战`
- **最多 3 步撤销**：按钮实时角标显示剩余可撤销步数
- **多槽本地存档**：自动存档 + 5 个手动存档槽位，切后台自动暂停计时与静音
- **历史战绩记录**：保留最近 50 局成绩、步数、时长与最高方块
- **应用内更新检测**：启动自动检查或设置页手动检查 GitHub Releases 最新版本，一键下载同签名 APK 覆盖安装（保留存档）

---

## 📲 下载与游玩

### Android 手机（APK）
前往 [Releases 页面](https://github.com/TDDZ-create/2048-game/releases/latest) 下载最新的 `2048-v*.apk` 直接安装即可，**完全离线运行**，无需联网权限以外的任何敏感权限。

### 电脑 / 手机浏览器
克隆或下载仓库后，使用任意本地静态服务运行（例如 `python -m http.server`），或直接打开 `index.html` 即可体验（方向键 / `WASD` / 鼠标拖拽 / 触屏滑动均支持）。

---

## 🛠 本地开发与云端自动发版

### 本地同步与调试
```bash
# 安装 Capacitor 依赖
npm install

# 将根目录前端文件与 assets/ 音频同步至 www/ 并更新 Android 工程
npm run sync

# 本地编译调试版 APK（需安装 JDK 17 与 Android SDK）
npm run build:debug
```

### GitHub Actions 自动签名打包
本项目已配置 [.github/workflows/release-apk.yml](.github/workflows/release-apk.yml)：
1. 在仓库 **Settings → Secrets and variables → Actions** 中配置 4 个签名密钥：`ANDROID_KEYSTORE_BASE64`、`ANDROID_STORE_PASSWORD`、`ANDROID_KEY_ALIAS`、`ANDROID_KEY_PASSWORD`；
2. 每次完成修改后提交并推送 `v*` 格式版本标签：
   ```bash
   git tag -a v1.2.1 -m "Release v1.2.1"
   git push origin v1.2.1
   ```
3. GitHub Actions 将自动注入版本号、同步前端资源、编译签名版 APK 并发布至 Releases，手机端打开 App 即可检测到新版本。

---

## 📁 项目结构

```text
2048-game/
├── index.html                        # 游戏主程序（UI、6 套主题、引擎、粒子、双轨音频）
├── manifest.json / sw.js             # PWA 清单与离线缓存
├── assets/                           # 6 首无缝循环主题背景配乐（Ogg Vorbis）
├── icons/                            # PWA 应用图标
├── www/                              # Capacitor 打包构建目录（由 npm run sync:web 同步）
├── android/                          # Capacitor Android 工程与自适应桌面图标
├── .github/workflows/release-apk.yml # GitHub Actions 自动签名打包与发布流水线
├── capacitor.config.json             # Capacitor 配置
└── package.json                      # 依赖与构建脚本
```

## 🔧 技术栈

| 层面 | 技术 |
| :--- | :--- |
| 前端界面 | 纯 HTML5 / CSS3 / 原生 ES6+（零第三方前端框架） |
| 动效与特效 | CSS `translate3d` GPU 合成 + 高清 Canvas 粒子/礼花 |
| 音频系统 | Web Audio API（五声音阶合成 + `AudioBufferSourceNode` 采样级无缝循环） |
| 移动端封装 | Capacitor 6 + `@capacitor/haptics` |
| 持续发布 | GitHub Actions + Gradle 8.2 + Release 自动签名 |

---

## 📝 许可

MIT License — 欢迎自由学习、修改与二次创作。
