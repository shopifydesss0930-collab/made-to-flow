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
- Slogan：你享受当下，流程交给我们。/ You enjoy the moment. We take care of the flow.
- 报价不公开固定配套，按婚礼规模报价。

## 视觉（V4，已确认，不要改）
- 象牙 #F4EFE6（主底色）· 深酒红褐 #2A1514（文字和深色段落）· 酒红 #6E1F1E（只用在 CTA）。
- 字体（V6，2026-12-17 老板指定，取代 V4 的 Noto Serif SC / Manrope；预览中）：英文标题 Cormorant Garamond 400 · 中文标题 Noto Sans SC 300 · 中文内文 Noto Sans SC 400 · 英文内文 / 导航 DM Sans 400 · 按钮 DM Sans 500。标题不要全部加粗，中文标题字距放宽（约 .06em）。
- 风格：编辑式婚礼杂志感，大图与留白交替。深色段落里的按钮用象牙色。
- **已否决**：常青绿 / 森林绿、薄荷绿、Crimson 红字标题、全暗色版。

## 文案规则（2026-12-17，老板给的 ChatGPT 文案版本为准）
- 对象是马来西亚华人新人：全站简体中文，自然、优雅、温暖、专业，不要英文直译感、不要像企业报告或推销。
- **中英搭配（老板 12:55 更正：不要全部华语）**：英文当作品牌点缀保留——Wedding Flow Designer & Coordinator、区块小标题（Why Made To Flow、What we take care of、Real weddings…）、服务英文名、流程步骤英文、People/Emotions/Flow/Execution、Cormorant 斜体英文短句（Your wedding, our flow 等）、选单小字。**中文句子里**照老板的华语文案：vendor → 合作团队，timeline → 时间表，cue → 提示，Plan B → 应变方案，sound check → 音响测试，Wedding Planner / Coordinator → 婚礼策划师 / 婚礼统筹师。
- **避免用语**：顺顺走完、对好时间、写在纸上的计划真的发生、从现场经验长出来的品牌、你看不到的细节、你只管享受（不要重复用）。
- **标点**：标题、副标题、按钮、短句不加句号；长段落自然用逗号和必要标点，不要每句都加句号。
- **Slogan（V7）**：你只管享受婚礼的每一刻 / 其余的，交给我们。结尾：把美好留给婚礼当天。
- **新人评价**：中文评价一字不改（繁体只转简体）；英文评价（Wilson & Christie）用英文原文做主要引言，下面小字附华语翻译。不编造评价或成绩，不把评价挂到别的新人名下。

## 网站结构
- 静态 HTML，没有构建步骤。`public/index.html` 是整个首页（CSS/JS 都写在里面），照片和影片在 `public/media/`。
- 首页顺序：Hero 轮播 → Intro → Why → 幕后时间线（影片）→ 服务（8 项）→ 流程（5 步）→ 真实婚礼 → 评价 → 关于 → 报价说明 → FAQ → 联络表单（生成 WhatsApp 讯息）→ 收尾 → Footer；有浮动 WhatsApp 按钮。
- **Hero 轮播**（`#heroMedia img` + `#heroDots button`，每 6 秒换一张）：加照片时也要加一个点按钮，数量要一样。每张用 `object-position` 调手机裁切。
  - 2026-12-17 现在 4 张：march-in.jpg（Wilson & Christie 新人进场、宾客拍手，第一张）→ penang-ceremony.jpg → kacey.jpg → jack-rebecca-stage.jpg（舞台切蛋糕；屏幕上的名字是 AI 修图写错的，所以移到最后，拿到正确版本再换）。
  - 旧的 jack-rebecca-cake.jpg 保留，DEXORA 作品区等地方可能还在用。
- **真实婚礼**（2026-12-07 更新）共 4 个，按日期由新到旧、左右交替：Wilson & Christie（28.11.2026，雨天换方案，主图 wilson-christie.jpg 新人在老木屋门前，附英文评价）→ Adrian & Kacey（12.09.2026）→ Jack & Rebecca（10.01.2026）→ Penang 海边证婚（还没有日期，先放最后）。Ziliang & Janice 不放案例（老板觉得礼堂场地不够漂亮，跟品牌感觉不配），只把评价放进「新人们说」；影片留给 IG / 小红书 / WhatsApp 跟进用（文件在 git 记录 029b0a6 里）。案例下的新人评价用 `.cap blockquote`；`.wed.wide` 是横版影片用的 3:2 样式，暂时没用到。
- **新人们说**（2026-12-07）：Adrian & Kacey → Ziliang & Janice → Penang → The Bride。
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
- 原则不变：动画是加分，不能改掉已确认的 V4 视觉和版面。

## 部署
- GitHub：shopifydesss0930-collab/made-to-flow。
- Cloudflare Worker：`madetoflow-site`（`wrangler.jsonc` 的 name 要跟它一样），推上 main 自动部署。
- 网址：https://madetoflow-site.shopifydesss0930.workers.dev （还没有自己的域名）。

## 待处理
- **V5 新结构预览（2026-12-17，等老板确认）**：`public/preview/index.html`，网址 /preview/（noindex）。老板确认了 7 个区块的新结构：① Hero（加一行「7 年+ 现场经验 · KL · Selangor · Penang · JB」）② Why Made To Flow（合并 Intro + Why，People/Emotions/Flow/Execution 改成一行）③ What We Do（8 项服务合并成 3 项 + 合作 5 步画线）④ Real Weddings（Wilson & Christie 主打 + 3 个小案例并排对齐；手机上小案例是「左图右字」的紧凑排列，不用左右滑——老板觉得左右滑很怪；「新人们说」合并成 4 句短引言，手机直排）⑤ Behind The Flow（幕后影片 + 5 个时间点 + 团队/关于，深色；照片只放 Desmond 一张，老板要求）⑥ Pricing & FAQ（同一区，FAQ 从 9 题减到 6 题）⑦ Let's Talk（收尾标语 + 4 栏表单，背景 penang-cake.jpg）。动画照 motion-design Premium。长度：电脑约 18→11 屏，手机约 23→14 屏。老板确认后：把 preview 的 `../media/` 改回 `media/`、拿掉 robots meta，覆盖 `index.html`，删掉 preview 文件夹，再更新本文件的「网站结构」。
- 买域名（候选 madetoflow.com / madetoflowwedding.com，在 Cloudflare 买）→ 之后加 sitemap / robots、Google Search Console、Google Business Profile、Web Analytics。
- 第一张 Hero 照片如果老板拿到名字正确的版本，就换掉。
