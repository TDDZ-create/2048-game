# 2048 经典益智游戏 — 华为手机版

一款功能完整的 2048 益智游戏，专为华为中端手机优化。

---

## ✨ 功能特性

- 🎮 **双模式**：经典 4×4 和进阶 5×5 棋盘
- 🎨 **四套主题**：经典暖色 / 暗色护眼 / 极简黑白 / 华为风格，一键切换
- 🔊 **音效系统**：Web Audio API 合成，可自由开关
- ✨ **动画特效**：方块出现、合并弹跳、连击提示，可自由开关
- 💾 **多槽存档**：5 个存档槽位，自动保存 + 手动存档
- 📊 **完整统计**：当前分数、历史最高分、步数、时长、最高方块
- 📜 **历史记录**：保存最近 50 局成绩
- ↩ **一步撤销**：支持撤销上一步操作
- 🏆 **达到 2048 胜利后可继续挑战**
- 📱 **竖屏适配**所有尺寸的华为手机
- 📴 **完全离线**运行

---

## 🚀 快速开始（浏览器）

直接用浏览器打开 `index.html` 即可玩。

---

## 📦 打包为 APK 安装到华为手机

下面提供 **两种方法**，任选其一。

---

### 方法一：Capacitor 打包（推荐 ⭐，正规 APK）

这是最正规的方式，生成的 APK 可以在华为应用市场上架。

#### 第一步：安装 Node.js

1. 打开浏览器，访问 **https://nodejs.org**
2. 下载 **LTS 版本**（例如 Node.js 20.x），选择 `Windows (.msi)` 安装包
3. 双击下载的 `.msi` 文件，一路点 "Next"，全部用默认设置安装
4. 安装完成后，打开「命令提示符」（按 `Win + R`，输入 `cmd`，回车）
5. 输入以下命令，确认安装成功：
   ```
   node -v
   npm -v
   ```
   正确的话会显示版本号，比如 `v20.10.0` 和 `10.2.3`

#### 第二步：安装 Java JDK

1. 打开浏览器，访问 **https://adoptium.net**
2. 下载 **JDK 17**（选择 `Windows x64`，`.msi` 格式）
3. 双击安装，全部默认设置即可
4. 安装后验证：在命令提示符中输入：
   ```
   java -version
   ```
   正确显示 `openjdk version "17.x.x"` 即可

#### 第三步：安装 Android Studio

1. 打开浏览器，访问 **https://developer.android.com/studio**
2. 点击 **Download Android Studio**，下载 Windows 版（约 1GB）
3. 双击安装，一路点 "Next" 用默认设置
4. 安装完成后，首次启动 Android Studio：
   - 会提示下载 Android SDK，点 **Next** 然后 **Finish**
   - 等待 SDK 下载完成（可能需要 10-20 分钟，取决于网速）
   - 下载完成后出现 "Welcome to Android Studio" 界面即可

#### 第四步：安装项目依赖

1. 把 `2048-game` 整个文件夹放到一个方便的位置（比如 `C:\2048-game`）
2. 打开命令提示符，进入项目目录：
   ```
   cd C:\2048-game
   ```
3. 安装依赖包：
   ```
   npm install
   ```
   等待下载完成（约 1-2 分钟）

#### 第五步：构建 Android 项目

依次执行以下命令（在项目目录中）：

```bash
# 1. 初始化 Capacitor 项目（如果还没初始化过）
npx cap init 2048 com.game2048.huawei

# 2. 安装 Android 平台支持
npm install @capacitor/android
npx cap add android
```

执行完后，项目目录中会出现一个 `android` 文件夹。

#### 第六步：同步游戏文件到 Android 项目

```bash
npx cap sync
```

这条命令会把 `index.html` 等文件复制到 Android 项目中。

#### 第七步：用 Android Studio 生成 APK

1. 打开 Android Studio
2. 在 Android Studio 中，点击 **File → Open**（或 "Open" 按钮）
3. 选择项目目录下的 **`android`** 文件夹（注意：是 `android` 文件夹，不是 `2048-game` 文件夹）
4. 点击 **OK**，等待项目加载完成（首次加载会下载 Gradle，需等待几分钟）
5. 加载完成后，在顶部菜单栏点击：
   - **Build** → **Build Bundle(s) / APK(s)** → **Build APK(s)**
6. 等待构建完成（约 2-5 分钟）
7. 构建成功后，右下角会弹出提示，点击 **locate** 即可打开 APK 所在文件夹
8. APK 文件路径是：`android\app\build\outputs\apk\debug\app-debug.apk`

#### 第八步：安装到华为手机

1. 将 `app-debug.apk` 文件通过以下任一方式传到手机：
   - 用 USB 数据线连接电脑，复制到手机存储
   - 通过微信/QQ 的文件传输助手发送
   - 通过华为分享（Huawei Share）
2. 在手机上打开「**文件管理**」App，找到这个 APK 文件
3. 点击 APK 文件，系统会提示「禁止安装未知来源应用」
4. 点击「**设置**」，打开「允许安装未知应用」开关
5. 返回，再次点击 APK 文件，点击「**安装**」
6. 安装完成后即可在桌面找到「**2048**」图标

---

### 方法二：使用在线打包工具（最简单，无需装任何软件）

如果你不想安装 Android Studio（约 10GB），可以用在线工具。这种方法缺点是可定制性差，但够用。

#### 推荐工具：PWA Builder

1. 先把整个 `2048-game` 文件夹压缩成 `.zip` 文件
2. 上传到一个可以公开访问的网址（推荐以下免费方案）：

**方案 A：用 GitHub Pages（免费）**
1. 注册 GitHub 账号：https://github.com
2. 创建一个新仓库（Repository），命名为 `2048-game`
3. 把 `2048-game` 文件夹里的所有文件上传到仓库
4. 在仓库 Settings → Pages → Branch 选 `main` → Save
5. 几分钟后得到网址：`https://你的用户名.github.io/2048-game/`
6. 确认浏览器能打开这个网址看到游戏

**方案 B：用 Netlify Drop（最简单）**
1. 打开 https://app.netlify.com/drop
2. 把整个 `2048-game` 文件夹**直接拖入**网页中
3. 等待上传完成，自动生成一个网址（如 `xxx-xxx-xxx.netlify.app`）
4. 在浏览器中确认能打开游戏

#### 然后生成 APK：

1. 打开 https://www.pwabuilder.com
2. 在输入框中粘贴你的网址
3. 点击 **Start**，等待分析完成
4. 分析完成后，在 "Android" 卡片上点击 **Store Package**
5. 按提示填写应用信息（名称：2048，包名：com.game2048.huawei）
6. 点击 **Download Package**，得到一个 `.zip` 文件
7. 解压这个 `.zip`，里面包含 `.apk` 文件
8. 按照方法一「第八步」安装到手机

---

### 方法三：使用命令行直接生成 APK（进阶）

如果你已经安装了 Android Studio 但不想打开它，可以用命令行：

```bash
cd C:\2048-game

# 确保已经完成 cap add android 和 cap sync

# 进入 android 目录
cd android

# 生成调试版 APK（Windows）
gradlew assembleDebug

# APK 在：android\app\build\outputs\apk\debug\app-debug.apk
```

---

## 🎯 游戏玩法

- **滑动屏幕**移动方块（上下左右）
- 相同数字的方块碰撞后**合并**为它们的和
- 每次移动后随机出现一个 **2**（90%）或 **4**（10%）
- 出现 **2048** 方块时获胜 🎉
- 棋盘满且无法移动时游戏结束

---

## 🔧 常见问题

**Q: 安装 APK 时提示"解析包错误"？**
A: 检查手机 Android 版本是否 ≥ 7.0（2017年后的手机都满足）。

**Q: 游戏安装后打不开/闪退？**
A: 尝试用「方法一」重新构建，确保 `npx cap sync` 执行成功。

**Q: 想换应用图标？**
A: 在 `android/app/src/main/res/` 目录下替换对应尺寸的 `ic_launcher.png` 文件。

**Q: localStorage 数据会被清除吗？**
A: 卸载 App 会清除游戏存档。正常使用不会丢失数据。

---

## 🛠 技术栈

| 层面 | 技术 |
|------|------|
| 前端 | 纯 HTML/CSS/JS（零依赖） |
| 棋盘 | CSS Grid + 绝对定位 |
| 动画 | CSS transition + keyframes |
| 音效 | Web Audio API 合成 |
| 存储 | localStorage |
| 打包 | Capacitor 6 → Android APK |
| 离线 | Service Worker 缓存 |

---

## 📁 文件列表

```
2048-game/
├── index.html               ← 主游戏（包含全部代码）
├── manifest.json            ← PWA 配置
├── sw.js                    ← 离线缓存 Service Worker
├── package.json             ← npm 依赖
├── capacitor.config.json    ← Capacitor APK 配置
├── icons/                   ← 应用图标（可替换）
└── README.md                ← 本说明文档
```

---

## 📝 许可

MIT License — 自由使用、修改、分发
