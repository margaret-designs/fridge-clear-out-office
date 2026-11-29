# 冰箱清库存事务所 · Fridge Clear-Out Office

报上冰箱里剩下的食材，所长帮你凑一顿。

一个可以直接在浏览器里用的菜谱小站：在冰箱里点亮你有的食材，它会告诉你哪些菜齐全能做、哪些还差几样，帮你抽签决定今天吃什么，并把要买的东西按超市分区列成小票。

## 怎么用

1. 打开冰箱，有什么就点亮什么。找不到的在搜索框里搜，回车放进冰箱。
2. 右边门上的调料默认家里有，用完了点一下划掉。
3. 去菜谱晾衣绳上挑菜，加进今日菜单，小票会算出还要买什么。

烘焙类菜谱可以在详情里切换 °C / °F、克 / 杯。

## 装成 App（推荐）

- **iPhone / iPad**：用 Safari 打开，点「分享」→「添加到主屏幕」。
- **安卓 / 电脑版 Chrome、Edge**：页面最下方点「安装到桌面」，或地址栏右侧的安装图标。

装好后从桌面图标打开，全屏、没有地址栏，没网也能打开。iPhone 上的 Safari 会清理 7 天没访问过的网站数据，装到主屏幕的 App 不受这个限制，所以你收录的菜谱更不容易丢。注意 iPhone 上 App 和 Safari 是分开存储的：如果已经在 Safari 里收录过菜谱，先在 Safari 页面底部「导出备份」，再到 App 里「导入」。

## 你的数据在哪

- **官方菜谱**（`recipes.json`）：所有人看到的都一样，维护者更新后会自动出现在每个人的页面上（打开时以及之后每隔几分钟检查一次）。
- **你自己收录的菜谱、冰箱里点了什么、今日菜单**：只存在你自己的浏览器里，不会上传，别人看不到。可以在页面最下方「导出备份 / 导入」，用来换设备或备份。清除浏览器数据会把它们一起清掉。

## 更新官方菜谱（维护者）

编辑 `recipes.json` 并提交，GitHub Pages 大约一分钟后上线，所有打开着的页面会在几分钟内自动拿到新菜谱。每道菜的字段和现有条目一致（`title`、`ingredients`、`steps`、可选的 `title_en` / `steps_en` 等）。

> 中文字体文件只包含网站现在用到的字。新菜谱里如果出现新的汉字，会先用系统宋体显示，需要重新生成字体子集。

## 致谢

- 部分菜谱整理自小红书「做饭人」收藏，每道菜的详情页都署名原作者并附原笔记链接。
- 字体：Kingthings Trypewriter 2（英文）、又又意宋（中文）。

---

**Fridge Clear-Out Office** — tap what's in your fridge, see what you can cook, draw a random dinner, and get a shopping list grouped by supermarket aisle. Official recipes live in `recipes.json` and update for everyone automatically; anything you add stays in your own browser.
