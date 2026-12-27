# MADE TO FLOW 项目记忆（每次开始工作前先读）

## 老板与沟通方式
- 老板 Desmond（Team Leader），初学者，用中文沟通。解释要简单、一步一步说。
- 不要大规模重做网站，不要推翻已确认的设计。先说方案，再做。
- 这个仓库直接推到 main 就会自动上线（Cloudflare Worker `madetoflow-site`）。小改动（换照片、改文字）可以直接推；大改动先给老板看预览。
- 跟 DEXORA 是两个不同的生意、不同的仓库，不要混在一起。

## 生意是什么
- Made To Flow：婚礼流程设计与统筹（Wedding Flow Designer & Coordinator），Kuala Lumpur，服务整个西马（KL、Selangor、Penang、JB）。
- 目标客户：已经订好 vendor、缺人把流程串起来的新人（主要华人新人）。
- 主 CTA：WhatsApp 010-568 1636。电邮 madetoflowevent@gmail.com · IG @made_to_flow。
- Slogan（V7）：你只管享受婚礼的每一刻 / 其余的，交给我们 · You enjoy the moment — we take care of the flow。
- 报价不公开固定配套，按婚礼规模报价。

## 视觉（颜色 V4 + 字体 V6，已确认，不要改）
- 象牙 #F4EFE6（主底色）· 深酒红褐 #2A1514（文字和深色段落）· 酒红 #6E1F1E（只用在 CTA）。
- 字体（V6，2026-12-17 老板指定，取代 V4 的 Noto Serif SC / Manrope，已上线）：英文标题 Cormorant Garamond 400 · 中文标题 Noto Sans SC 300 · 中文内文 Noto Sans SC 400 · 英文内文 / 导航 DM Sans 400 · 按钮 DM Sans 500。标题不要全部加粗，中文标题字距放宽（约 .06em）。
- 风格：编辑式婚礼杂志感，大图与留白交替。深色段落里的按钮用象牙色。
- **已否决**：常青绿 / 森林绿、薄荷绿、Crimson 红字标题、全暗色版。

## 文案规则（2026-12-17，老板给的 ChatGPT 文案版本为准）
- 对象是马来西亚华人新人：全站简体中文，自然、优雅、温暖、专业，不要英文直译感、不要像企业报告或推销。
- **中英搭配（老板 12:55 更正：不要全部华语）**：英文当作品牌点缀保留——Wedding Flow Designer & Coordinator、区块小标题（Why Made To Flow、What we take care of、Real weddings…）、服务英文名、流程步骤英文、People/Emotions/Flow/Execution、Cormorant 斜体英文短句（Your wedding, our flow 等）、选单小字。**中文句子里**照老板的华语文案：vendor → 合作团队，timeline → 时间表，cue → 提示，Plan B → 应变方案，sound check → 音响测试，Wedding Planner / Coordinator → 婚礼策划师 / 婚礼统筹师。
- **避免用语**：顺顺走完、对好时间、写在纸上的计划真的发生、从现场经验长出来的品牌、你看不到的细节、你只管享受（不要重复用）。
- **标点**：标题、副标题、按钮、短句不加句号；长段落自然用逗号和必要标点，不要每句都加句号。
- **Slogan（V7）**：你只管享受婚礼的每一刻 / 其余的，交给我们。结尾：把美好留给婚礼当天。
- **新人评价**：中文评价一字不改（繁体只转简体）；英文评价（Wilson & Christie）用英文原文做主要引言，下面小字附华语翻译。不编造评价或成绩，不把评价挂到别的新人名下。

## 网站结构（V7，2026-12-17 上线）
- 静态 HTML，没有构建步骤。`public/index.html` 是整个首页（CSS/JS 都写在里面），照片和影片在 `public/media/`。
- **7 个区块**：① Hero（轮播 + 「你只管享受 / 婚礼的每一刻」）② Why Made To Flow（四个理念 01 · People 以人为本…）③ What we take care of（3 项服务 + From plan to flow 5 步，有画线动画）④ Real weddings, real moments（Wilson & Christie 主打 + 3 个小案例 + 4 句评价；手机上小案例「左图右字」，**不用左右滑**）⑤ Behind the flow（深色：幕后影片 + 5 个时间点 + People behind the flow，**只放 Desmond 照片**）⑥ Designed around your wedding + FAQ 6 题 ⑦ Let's talk（收尾标语 + 6 栏表单生成 WhatsApp 讯息，背景 penang-cake.jpg）→ Footer。浮动 WhatsApp 按钮滑到联络区会隐藏。
- 导航：服务内容 · 婚礼作品 · 幕后点滴 · 服务报价与常见问题 · 预约婚礼咨询。
- 旧版 14 区块在 git 记录 c3d9efd 里，要对照可以翻出来。
- **Hero 轮播**（`#heroMedia img` + `#heroDots button`，每 6 秒换一张）：加照片时也要加一个点按钮，数量要一样。每张用 `object-position` 调手机裁切。
  - 现在 4 张：march-in.jpg（Wilson & Christie 新人进场，第一张）→ penang-ceremony.jpg → kacey.jpg → jack-rebecca-stage.jpg（屏幕上的名字是 AI 修图写错的，所以放最后，拿到正确版本再换）。
  - 旧的 jack-rebecca-cake.jpg、jack-rebecca.jpg（团队合照）保留，首页暂时没用。
- **婚礼作品**按日期由新到旧：Wilson & Christie（28.11.2026，雨天应变）→ Adrian & Kacey（12.09.2026）→ Jack & Rebecca（10.01.2026，影片 bts2）→ 槟城海边户外证婚（还没有日期，先放最后）。Ziliang & Janice 不放案例（礼堂场地不够漂亮），只放评价；影片留给 IG / 小红书 / WhatsApp 跟进（git 记录 029b0a6）。
- **评价**：首页最多 4 句短引言（Adrian & Kacey、槟城外地婚礼、新娘婚礼隔天的 WhatsApp、Ziliang & Janice），加上案例里的评价。新评价比最弱的好才替换；累积 6 个以上再开「全部评价」页。
- 照片放上来前先压缩（长边约 2000px 以内，JPG 质量约 82）。

## 电子请柬（E-Invitation）
- 在 `public/invite/<名字>/`，例如 `affinityx-goat`（GOAT 活动请柬：信封开场、蜡封、路线图、结尾影片）、`kacey-adrian`。
- 做请柬时用 mtf-e-invitation 技能。

## 动态效果 Skills（2026-12-17 加入，在 `.claude/skills/`）
- `motion-design`（LottieFiles，MIT）：动画的节奏、缓动、出场顺序原则。改网站或请柬的任何动画前先看。
  - Made To Flow 用 **Premium（高级 / 编辑杂志感）** 风格：缓动 `cubic-bezier(0.4,0,0.2,1)`，0% 回弹，不要弹跳，慢淡入 + 轻微位移（15–25px）或缩放 98%→100%，时长约 350 / 500 / 800ms。
  - 一定要加 `prefers-reduced-motion`；只动 transform + opacity；手机上少用视差。
  - Hero 视差不要用 scroll JS（老板 iPhone 上会卡）：V5 用 CSS `animation-timeline:scroll(root)`，不支援的浏览器就不动。导航栏不要用 backdrop-filter 模糊（滑过大图时很耗手机效能）。
  - 它的 Creator MCP（导出 MP4 / Lottie 文件）是 LottieFiles 的付费外部服务，老板没要求就不要推荐。
- `css-animation`（neonwatty，MIT）：做独立的 HTML/CSS 小动画（例如「流程 5 步」示范动画）。原文要用 Claude in Chrome；在云端就用已装好的 Playwright 截图检查。
- 原则不变：动画是加分，不能改掉已确认的视觉和版面。

## 做网站 / 检查网站 Skills（2026-12-27 加入，Anthropic 官方，Apache 2.0）
- `frontend-design`：做新页面或新请柬时的设计方法（先定颜色 / 字体 / 版面计划，再写代码，最后截图自我检查）。
  - **老板已确认的视觉和文案永远优先。** 这个 skill 把「象牙底 + 衬线大标题」列为 AI 常见套路，但那是 Made To Flow 已确认的 V4 品牌，不能因此改掉。它的提醒只用在新东西（新请柬、新页面）还没定的部分。
  - 它建议动画集中在一个重点时刻，不要每段都淡入上浮：跟 motion-design 一起用时，以这条为准，免得网站看起来像模板。
- `webapp-testing`：用 Playwright 打开网页、截图、点按钮、看 console 错误。
  - 这个容器里 Python 版 Playwright 没装，Node 版已装好（`require('playwright')`），用 Node 写一样的检查就可以。
  - 推上线前至少检查：手机（390px）和电脑截图、console 没有错误、Hero 轮播点按钮数量对、WhatsApp 链接正确。
- `playwright-cli`（Microsoft 官方，Apache 2.0，2026-12-27 加入）：用命令一步一步操作浏览器（打开、点、截图、看 console、模拟手机、`set-reduced-motion`、录影片）。快速检查网站优先用它。
  - 云端容器没有 `playwright-cli` 命令，但已装的 Playwright 自带：用 `node /opt/node-tools/node_modules/playwright/cli.js cli <命令>` 代替 `playwright-cli`。
  - 本地检查：在 `public/` 跑 `python3 -m http.server 8765`，再 `open http://localhost:8765/ --mobile`。用完要 `close`，并停掉 server。
  - 云端容器默认连不到线上网址（workers.dev），要老板在环境设置允许才可以检查线上版本。
  - 它产生的 `.playwright-cli/` 快照文件夹已写进 `.gitignore`，不要推上 GitHub。

## 部署
- GitHub：shopifydesss0930-collab/made-to-flow。
- Cloudflare Worker：`madetoflow-site`（`wrangler.jsonc` 的 name 要跟它一样），推上 main 自动部署。
- **正式网址：https://madetoflowevent.com**（2026-12-22 老板在 Cloudflare 接上的自定义域）。旧网址 madetoflow-site.shopifydesss0930.workers.dev 还能打开，首页有 canonical 指向新域名。
- www.madetoflowevent.com 也接好了（2026-12-23）。**但 2026-12-23 晚上老板实测：只有 www.madetoflowevent.com 打得开，没有 www 的 madetoflowevent.com 打不开。** 修好前给客户的 link 一律用 www。待查：Worker → Settings → Domains & Routes 里 madetoflowevent.com 是否 Active、DNS 里 @ 记录是否挡住。修好前首页 canonical 指向打不开的网址，对 SEO 不利。
- 请柬设计室：`/studio/?code=<访问码>`（只给已付款顾客），模板在 `public/invite/_studio/`，顾客设定在 `public/studio/c/<访问码的 sha256>.json`，robots 已挡。
- `public/robots.txt`（挡掉 /invite/，新人请柬不进 Google）和 `public/sitemap.xml`（只放首页）。
- madetoflow.com 已经被别人用了（Etsy 商店），不要再推荐。

## 待处理
- Google Search Console（验证网站、提交 sitemap）→ Google Business Profile → Cloudflare Web Analytics。
- 第一张 Hero 照片如果老板拿到名字正确的版本，就换掉。
