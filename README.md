# 魔道祖师2048

《魔道祖师》主题的 2048，小米手环 Vela 快应用（Vela JS）。浅色 = 魏无羡（暖米 / 朱红 / 鎏金），深色 = 蓝忘机（深墨蓝 / 冰蓝）。

基于 [B2048](https://github.com/CheongSzesuen/B2048) 改造，只替换背景图、色板、关于页与图标，游戏逻辑与布局沿用上游。

![主界面](preview/cover.png)

## 机型与包

| 机型 | 屏幕 | 用哪个包 |
| --- | --- | --- |
| 手环 9 / 9 NFC / 10 / 10 NFC / 11 / 11 NFC | 212×520 | `212` 版（`designWidth: 212`），六个机型共用同一个包 |
| 手环 9 Pro / 10 Pro | 336×480 | `Pro` 版（`designWidth: 336`），两个机型共用 |

注意：`designWidth` 必须写成**数字**（212 / 336）。写成字符串会回退到 750，界面只占屏幕四分之一。

## 功能

- 经典 2048 玩法，滑动合并，最高分记录
- 单步撤销
- 亮色 / 暗色主题切换
- 计分模式切换：分数 / 最大方块
- 实验动画开关
- 进度自动保存（`internal://files/2048/game_data.json`）

## 与上游的差异（性能相关）

- 渲染只写真正变化的格子。上游每一步会把 16 格的文字和底色全量重写（每步 32 次数据更新），手环上明显掉帧
- 方块位移按格子编号数学计算（列步长 48px、行步长 49px），不再调用 `getBoundingClientRect`，省掉每步 2×N 次跨进程查询
- 松手清理只处理真正移动过的方块
- 存档改为 600ms 防抖，`onHide` / `onBackPress` 兜底写盘
- 触控不等系统 swipe 抬手：`touchmove` 位移超过 12px 即判定方向并走一格，用 400ms 时间窗吞掉随后的 swipe，避免一次滑动走两格

## 构建

需要自备签名证书（本仓库不含证书与私钥）：

```
sign/certificate.pem
sign/private.pem
```

`aiot.config.js` 里已指向这两个路径。然后：

```bash
npm install
npx aiot release
```

产物在 `dist/cn.xiatou.mdzs2048.release.<version>.rpk`。

## 资源

`src/common/` 里的棋盘底图（`bg1_v9.png` / `bg2_v9.png`）是按方块坐标绘制好再量化的 256 色 PNG：

- 棋盘底板 `6,173 – 200×203`，四边各留 6px，在 212 宽的屏上严格居中
- 格子列起点 12，步长 48；行起点 179，步长 49；格子 44×44
- 底板与格子都是半透明，能透出人物

生成脚本见 `tools/make_bg.py`，需要把人物原图放到 `design/raw/` 下。

## 致谢

- [B2048](https://github.com/CheongSzesuen/B2048) / [lst 的 2048](https://github.com/leset0ng/B2048)：游戏逻辑与布局
- 立绘与底图素材来自网络，仅作个人学习使用

## 许可

GPL-3.0，沿袭上游。