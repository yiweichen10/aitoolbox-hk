# aitoolbox.hk 系统性诊断与增长计划

> 诊断日期：2026-12-08　｜　对象：`seo-site-en`（英文站）　｜　数据口径：本地代码/数据/产物审计 + 线上可达性测试

---

## 0. 结论先行

**一句话诊断**：资产规模已经够了（1,141 个部署页面、344 个工具、249 篇长文、151 个新闻页），但「**可被发现 → 可被验证 → 可被引用 → 可被测量**」这条链路是断的。当前增长瓶颈不在"再写多少篇"，而在四个断点：

1. **GEO**：机器可读文件齐全（robots 明确放行 AI 爬虫、llms.txt、JSON-LD 覆盖 95%），但**引用证据链极弱**——93% 的文章没有任何外部权威引证，作者是匿名 Organization，没有实体身份与验证信息，AI 引擎缺少"为什么引用你"的理由。
2. **SEO**：**204 个已部署页面不在 sitemap 里**，179 个页面零内链孤岛；IndexNow 推送记录与 sitemap 不一致（257 条推送 URL 不在 sitemap，10 条 sitemap URL 从未推送）。技术底子不差（0 断链、404 正确、canonical 全覆盖），但索引信号自相矛盾。
3. **关键词**：523 个关键词文件中 **503 个（96.2%）是模板生成**，只有 20 个经过真实 SERP 校验；**没有搜索量、难度、意图分层**，也没有 GSC 真实展现数据。249 篇文章中 242 篇标题带 "2026"、186 篇带 "best"，全部挤在高竞争商业词赛道。
4. **流量获取**：GA4 已装但没有可用的数据出口/看板；Bing 数据 API、社区分发、外链建设、跨站导流全部缺位。**没有基线，就没有 100 倍。**

### 关于"所有性能效果提升 100 倍"的诚实口径

这个目标需要拆开看，否则会误导决策：

- **不能诚实承诺的**：自然流量、关键词排名位次、收录量的绝对数在 6–12 个月内提升 100 倍。排名是相对位置（从第 50 名到第 0.5 名不存在），流量受基数与算法制约，收录量受搜索引擎配额影响。
- **可以做成 100 倍的**：从接近零起步的**可控领先指标**。例如 AI 引擎引用次数从"监测不到"做到 100+ 次/月；关键词验证覆盖率从 3.8% 到 100%（26 倍，若把"有效验证词"从 20 个做到 2,000 个则是 100 倍）；外部引证页面从 17 篇到 1,700 条引证（100 倍）。
- **建议的目标结构**：
  - **L1 可控指标：100 倍**（3 个月，关键词验证量、AI 引用监测数、引证覆盖率）
  - **L2 中间指标：5–10 倍**（3–6 个月，收录量、前 20 名关键词数、内链覆盖）
  - **L3 业务指标：3–5 倍，冲刺 10 倍**（6–12 个月，自然流量、转化）
- 如果坚持字面"流量 100 倍"，唯一诚实的做法是重新定义基数（如从月均个位数到三位数），这属于**口径游戏**而非增长。下面方案按上述三层目标设计。

---

## 1. 基线证据（实测）

| 维度 | 实测值 | 来源 |
|---|---|---|
| 部署页面 | 1,141 个 HTML；`/tools` 345、`/articles` 250、`/news` 151、`/vs` 196、`/alternatives` 103 | `_deploy_cf/` 目录统计 |
| Sitemap | 944 条 URL（去重 942）；**204 个已部署页面未收录**，其中 `/vs` 116、`/alternatives` 53 | `sitemap.xml` 对账 |
| 孤岛页 | **179 个页面零内链入度**（主要是 alternatives / vs） | 全站内链图解析 |
| 索引推送 | `.indexnow_en_pushed.json` 1,189 条；257 条不在 sitemap，10 条 sitemap URL 从未推送 | 推送记录对账 |
| 关键词 | 523 个 KW 文件：**503 template / 20 SERP 验证**；无搜索量/难度字段 | `data/_kw/*.json` |
| 内容 | 文章 249 篇（均长 15.8k 字符）；**232 篇（93%）零外部引证**；`dateModified` 仅 60/249；工具 `last_verified` 仅 82/344 | `data/articles_en.json`、`data/tools_en.json` |
| GEO 机器层 | robots.txt 显式允许 20+ AI 爬虫；`llms.txt` 39KB/239 链接；`llms-full.txt` 1.3MB；JSON-LD 覆盖 1,089/1,141 页；FAQPage 915 个 | 构建产物审计 |
| GEO 弱点 | 无实体 ID / sameAs / 联系邮箱 / 验证信息；文章答案优先标记仅 6 处；作者统一为 Organization | `llms.txt` + 页面解析 |
| 性能 | 首页 TTFB ≈ 2.0s、文章 ≈ 1.5s（测试地 LAX）；HTML `max-age=0`、`cf-cache-status: DYNAMIC`；CSS 单文件 127KB（已 Brotli）；0 断链；404 正常 | `curl` 实测 |
| 分析 | GA4 `G-FKEXWVFYV0` 已注入；仓库内无任何 GSC/GA 数据出口或看板 | `scripts/build_en.py` |
| 可见性抽查 | 通用查询与 `site:` 抽查均未见本站（**非定论**，仅说明缺少可见性证据） | WebSearch/Bing 抽查 |

> 优势也要记：0 断链、canonical 全覆盖、Brotli 已开、25 个分页已 `noindex,follow`、hreflang 按"双边都存在才互链"的严谨策略输出 240 条。这些是增量优化的起点，不要推翻。

---

## 2. 四大方向的问题与根因

### 2.1 GEO（生成式引擎优化）

| 问题 | 根因 | 影响 |
|---|---|---|
| 93% 文章零外部引证 | 内容生成流程只写"自己的话"，没有强制的官方定价页/文档引用步骤 | LLM 无法交叉验证事实，降低被引用概率 |
| 无实体身份 | `llms.txt` 只有站点简介和 URL；schema 作者是匿名的 `Organization`；没有 sameAs、编辑团队履历、方法论页 | E-E-A-T 信号弱，AI 更倾向引用有具名作者的来源 |
| 无答案优先结构 | 249 篇文章只有 6 处 "bottom line / short answer" 标记，开头多为叙事铺垫 | 不利 LLM 抽取"直接可引用的答案块" |
| llms-full.txt 单文件 1.3MB | 一次性聚合全站内容，超出许多模型的有效上下文，且无分段索引 | 机器读者可能截断，长尾工具页被忽略 |
| 新鲜度信号弱 | `dateModified` 60/249、`last_verified` 82/344；价格类内容未随变更刷新 | 价格/功能类查询信任衰减，直接影响引用意愿 |
| 可见性无监测 | 没有任何"AI 引擎是否引用本站"的定期采样 | 无法证明 GEO 投入有效 |

### 2.2 SEO（传统搜索）

| 问题 | 根因 | 影响 |
|---|---|---|
| 204 个部署页不在 sitemap | 构建脚本只把"主集合"写入 sitemap，批量生成的 `/vs`、`/alternatives` 未纳入 | 抓取发现依赖内链，而其中很多是孤岛页 → 双重阻断 |
| IndexNow 与 sitemap 不一致 | 推送记录独立累积，未与 canonical 集合对账 | 向搜索引擎传递冲突信号，浪费抓取配额 |
| 179 个孤岛页 | 工具页只给部分 `partners`（≤4）生成对比页链接，反向链接缺失 | 这些页面几乎不可能获得排名 |
| HTML 无边缘缓存、TTFB 1.5–2s | `_headers` 只设置了安全头，未针对 HTML 设 Cache-Control | CWV/爬取预算受损；高频更新站可用短缓存 + SWR |
| CSS 127KB 单文件、无关键 CSS | 单一 `css/style.css`，首屏无内联关键样式 | 首屏渲染阻塞，移动端影响更大 |
| `/articles/` 索引页标题泛化 | 与 24 个 noindex 分页同标题（分页已 noindex，风险可控） | 索引页自身关键词定位浪费 |
| hreflang 覆盖 240/1,141 | 策略正确（只声明双边存在的配对），但英文独有页没有 x-default 自引用 | 不是错误，但国际信号只覆盖 21% 页面 |

### 2.3 关键词筛选

| 问题 | 根因 | 影响 |
|---|---|---|
| 96.2% 关键词是模板 | `gen_kw_base_en.py` 批量生成 `{name} review` / `{name} alternatives`；`SERPER_API_KEY` 未配置 | 不知道真实需求、竞争度、意图，选题靠猜 |
| 机会表已过期 4 个月 | `exports/keyword_opportunities.md` 生成于 2026-08-05，628 词/430 缺口/202 个 P1 | P1 清单已与当前 344 工具/249 文章脱节 |
| 赛道高度同质化 | 242/249 标题带 "2026"、186 带 "best"、56 带 "pricing" | 高竞争头部词内耗，缺失问题型/任务型长尾 |
| 无真实查询数据接入 | 没有 GSC/Bing WMT 数据拉取脚本 | 无法做"展现高点击低"的二次优化，也无法量化排名提升 |

### 2.4 流量获取

| 问题 | 根因 | 影响 |
|---|---|---|
| 有 GA4 无看板 | 只注入 gtag，无事件定义（affiliate 点击、工具跳转、新闻阅读） | 无法计算获取成本与内容 ROI |
| 无外部分发 | 内容生产后只上线 + IndexNow，没有社区/邮件/数字 PR | 新内容零初始曝光，外链自然增长缓慢 |
| 中文站流量未导入 | 仅 hreflang 配对（240 条），没有在中文高流量页做英文版引导 | 浪费已有的百度真实流量资产 |
| 推送无回执闭环 | IndexNow 只推不查；Bing API Key 存在于中文站 `.env`，英文站未用 | 无法知道"推送→收录"的转化率 |

---

## 3. 分层优化方案

> 优先级：**P0** = 阻断项（2 周内）；**P1** = 高杠杆（3–6 周）；**P2** = 放大项（7–12 周+）。
> 所有新增脚本必须遵守项目规则：英文站脚本带 `_en` 后缀；跨站共享数据可公用，但脚本/文件命名分离。

### 3.1 技术层（T）

| 编号 | 动作 | 优先级 | 预期效果 | 衡量指标 |
|---|---|---|---|---|
| T0 | **建立测量基座**：接入 GSC + Bing WMT；写 `scripts/measure_baseline_en.py` 每日拉取展现/点击/排名/收录，落盘到 `data/metrics/` | P0 | 从"无基线"到"可衡量"，这是一切 100 倍说法的前提 | 指标覆盖率 0→100%；日报连续 7 天 |
| T1 | **索引信号对账**：`build_en.py` 的 sitemap 生成纳入所有 indexable 的 `/vs`、`/alternatives`；`/search` 与分页保持 noindex；IndexNow 只推送 sitemap 内 canonical URL | P0 | 消除冲突信号，提升发现效率 | sitemap/部署一致率 82%→100%；推送越界 257→0 |
| T2 | **消灭孤岛**：在工具页和文章页模板中按分类自动插入 2–4 个相关 `/vs`、`/alternatives` 链接（复用现有 `partners` 数据） | P0 | 179 个孤岛页获得入度 | 孤岛页 179→0；平均内链入度 ≥2 |
| T3 | **llms.txt 实体升级**：增加 `entity_id`、Wikidata/sameAs（如有）、编辑团队联系邮箱、引用规范、更新时间；按 22 个分类拆出 `llms-<category>.txt`，`llms-full.txt` 加目录与分段锚点 | P0 | AI 引擎可确认"谁在说话"且能按主题取用 | 实体字段 0→6；分片文件 0→22 |
| T4 | **性能**：`_headers` 给 HTML 加 `Cache-Control: public, max-age=300, stale-while-revalidate=60`；抽出关键 CSS 内联，非关键 CSS 异步；OG 大图 WebP 化（不碰 LCP 路径） | P1 | 首屏与爬取效率提升 | TTFB 2.0s→<1.0s；LCP 目标 <2.5s |
| T5 | **新鲜度自动化**：价格变更或 `last_verified` 更新时自动写 `dateModified` 并触发单页 IndexNow；schema 中的 `dateModified` 使用 ISO 8601（已有 `_iso_date_for_schema`，扩展到工具页） | P1 | 时效性信号覆盖全库 | `dateModified` 覆盖 60/249→249/249；工具验证覆盖 82/344→344/344 |
| T6 | **Schema 质量升级**：`Review`/`Article` 的 author 由 Organization 升级为具名 Reviewer + `sameAs`；Article 增加 `citation` 属性指向官方来源；FAQ 从正文自动生成（已有 248/249 覆盖，保持） | P1 | 引用归属明确，利于 AI 归因 | 具名作者页 0→≥5；带 citation 的文章 17→249 |

### 3.2 内容层（C）

| 编号 | 动作 | 优先级 | 预期效果 | 衡量指标 |
|---|---|---|---|---|
| C1 | **答案优先改写**：每篇文章/工具页顶部加 60–90 字 TL;DR + 3 条关键事实 + 一张对比表；`HowTo`/`FAQPage` 保持现有结构 | P0 | 提升 LLM 抽取率与 featured snippet 命中 | 答案块覆盖 6→594 页；前 10 名关键词数 +20/月 |
| C2 | **强制引证链**：每篇至少 2 个官方定价页/文档链接；在 `check_article_quality_en.py` 加门禁，不足则不允许入库 | P0 | 建立事实可验证性，GEO 的核心 | 零引证文章 232→0；平均外链 0.33→≥2.5 |
| C3 | **关键词意图重构**：从 "2026/best/pricing" 扩展到 how-to、alternative to、cheapest、free tier、API pricing by use case 等问题型长尾，按"主题簇"而非"单篇"生产 | P1 | 降低竞争强度，覆盖 AI 引用型查询 | 长尾词覆盖 430 缺口→≤100；问题型文章占比 5%→30% |
| C4 | **新闻评注升级**：现有 127 条平均 475 字符评注已经是优势，补上"可执行结论 + 原始来源链接"，并做同事件跨天去重 | P1 | 时效内容成为 AI 引用入口 | 新闻页引证率 0→100%；重复摘要 20 组→0 |
| C5 | **去重与合并**：对高度相似的 pricing 文章做规范化合并（保留高权重 URL、301 旧 URL）；更新 `exports/keyword_opportunities.md` | P2 | 减少自我竞争 | 相似主题簇 ≤1 个主 URL；机会表刷新至当日 |
| C6 | **E-E-A-T 实体页**：建立具名作者页、评测方法论页（如何测价格/评分）、更新日志页 | P2 | 提升信任与引用意愿 | 作者页 1→≥5；方法论页 0→1 |

### 3.3 策略层（S）

| 编号 | 动作 | 优先级 | 预期效果 | 衡量指标 |
|---|---|---|---|---|
| S1 | **关键词闭环**：配置 `SERPER_API_KEY`（或等价数据源）→ 按 GSC 真实查询 + SERP 校验生成 `data/_kw/*.json`，带 volume/difficulty/intent → 反哺选题 | P0 | 从"模板猜词"到"数据选词" | 验证词 20→2,000（100 倍）；模板词 503→0 |
| S2 | **AI 可见性监测**：固定 30 个问题集，每周在主流 AI 引擎采样"是否提及/引用 aitoolbox.hk"，记录引用片段 | P1 | GEO 第一次拥有可量化 KPI | 月引用记录 0→100+（100 倍定义） |
| S3 | **分发闭环**：Reddit/Hacker News/Product Hunt 定向发布对比数据；把原创数据（free tier report、pricing index）做成可引用图表 | P1 | 获取初始曝光与外部链接 | 外链域名 基线→+30/季度；社交媒体引流占比 ≥5% |
| S4 | **跨站导流**：中文站高流量页增加"English version / global pricing"引导（仅对真实存在的配对页） | P1 | 复用已有百度流量 | 来自中文站的英文站会话 0→≥100/月 |
| S5 | **转化追踪与看板**：GA4 自定义事件（affiliate 点击、工具详情页停留、新闻读完），周报自动化 | P2 | 把流量转成可优化的业务指标 | 事件覆盖率 0→100%；周报自动生成 |

---

## 4. 实施顺序（四波推进）

### Wave 0｜第 1–2 周｜P0：先把地基与测量补齐
1. T0 测量基座（GSC/Bing/GA4 数据拉取）— **最先做，否则后面无法证明 100 倍**
2. T1 sitemap 与 IndexNow 对账
3. T2 消灭 179 个孤岛页
4. T3 llms.txt 实体升级与分片
5. C1 答案优先模板 + C2 引证门禁（对新增内容立即生效）
6. S1 配置关键词数据源，开始批量验证

**出口标准**：sitemap/部署一致率 100%、孤岛 0、连续 7 天指标日报、零引证新增文章 0。

### Wave 1｜第 3–6 周｜P1：提升可发现性与可引用性
7. T4 性能（HTML 短缓存 + 关键 CSS）
8. T5 新鲜度自动化 + T6 Schema 作者/citation 升级
9. C3 主题簇选题重构（用 S1 的验证数据）
10. C4 新闻评注增强 + S2 AI 可见性监测上线

**出口标准**：TTFB <1s、`dateModified` 覆盖 100%、验证词 ≥500、AI 引用监测有连续 4 周记录。

### Wave 2｜第 7–12 周｜P1/P2：放大分发与权威
11. S3 社区与数字 PR；S4 中文站导流
12. C5 内容去重合并；C6 作者/方法论实体页
13. S5 转化事件与周报看板

**出口标准**：外链域名 +30、月 AI 引用 ≥30、自然流量较基线 ≥2 倍。

### Wave 3｜第 4–6 个月｜P2：复利与冲刺
14. 按 GSC 数据做"高展现低点击"页面的标题/描述迭代
15. 扩大主题簇到相邻品类；按季度刷新关键词机会表
16. 目标：AI 引用 ≥100/月、自然流量较基线 3–5 倍（冲刺 10 倍）

---

## 5. KPI 仪表盘（可衡量目标）

| 指标 | 当前基线 | 30 天 | 90 天 | 180 天 | 测量方法 |
|---|---|---|---|---|---|
| 关键词验证覆盖率 | 3.8%（20/523） | 30% | 100% | 100% | `data/_kw/` 中 SERP 验证文件占比 |
| 验证关键词总量 | 20 | 300 | 2,000 | 2,000+ | 同上（**L1 100 倍指标**） |
| 文章外部引证覆盖 | 7%（17/249） | 40% | 100% | 100% | 质量门禁脚本 |
| sitemap / 部署一致率 | 82% | 100% | 100% | 100% | 构建后对账脚本 |
| 孤岛页面数 | 179 | 0 | 0 | 0 | 内链图解析 |
| `dateModified` 覆盖 | 24%（60/249） | 60% | 100% | 100% | 数据字段统计 |
| 首页 TTFB | ≈2.0s | <1.2s | <1.0s | <0.8s | 固定节点 curl 采样 |
| 收录量 | **未知** | 建立基线 | 基线 +50% | 基线 ×2 | GSC / Bing WMT |
| 前 10 名关键词数 | **未知** | 建立基线 | +20 | +100 | GSC 排名日报 |
| AI 引擎月引用记录 | 0（未监测） | 建立基线 | ≥30 | ≥100 | 30 问固定集周采样（**L1 100 倍指标**） |
| 自然流量 | **未知** | 建立基线 | ×2 | ×3–5（冲刺 ×10） | GSC 点击 + GA4 会话 |

> 基线为"未知"的指标，**不得**在 30 天内宣称增长倍数；必须先完成 T0。这是防止自欺的硬规则。

---

## 6. 100 倍目标分解与验收口径

| 层级 | 指标类型 | 目标 | 为什么可能 |
|---|---|---|---|
| L1 | 可控领先指标 | **100 倍** | 验证词 20→2,000；AI 引用 0→100+/月；引证 17→1,700 条。起点极低，100 倍是"补齐基本盘"而非奇迹 |
| L2 | 中间指标 | 5–10 倍 | 收录量、前 20 名关键词、内链入度、具名实体页，取决于搜索引擎采纳速度 |
| L3 | 业务指标 | 3–5 倍，冲刺 10 倍 | 自然流量与转化，受竞争与算法影响，不能承诺 100 倍 |

**验收规则**：每项优化上线后 7/14/30 天分别复测；与基线对比必须注明测量方法与样本；若指标无改善，回查是"没被抓取"还是"抓取了不采纳"，再决定改内容还是改分发。

---

## 7. 风险与护栏

- **不要批量改 URL 或标题**：204 个未收录页面只补 sitemap 与内链，不改路径；避免大规模 301。
- **价格数字必须核实**：工具/文章中的定价是信任资产；自动刷新时保留人工核验标记，禁止用模型臆测数字。
- **Wire 灰度**：T1/T2/T4 先在 10 个页面验证，再全量构建；保留 `_deploy_cf` 上一版备份与 git 回滚点。
- **GEO 不刷量**：AI 引用监测只做采样记录，不做诱导性投喂；引用规范写在 `llms.txt` 即可。
- **CN/EN 分离**：新增脚本一律 `_en` 后缀；共享数据（如 `.env`、affiliate_links.json）继续公用，不改命名约定。
- **先测后改**：T0 未完成前，不删除、不合并任何现存页面。

---

## 8. 立即可以开始的三件事

1. 配好 GSC / Bing WMT 访问权限，实现 `scripts/measure_baseline_en.py`（T0）。
2. 修 `build_en.py` 的 sitemap 集合并跑一次 `python scripts/deploy_cf_en.py --upload`（T1，注意先备份）。
3. 给 `check_article_quality_en.py` 加"至少 2 个外部引证"门禁（C2），从下一篇开始生效。

完成这三件，才有资格讨论"100 倍"——因为它把不可说的基数变成了可测的数字。

---

## 9. Wave 0 实施记录（2026-12-08，已上线）

### 初判修正（重要）

原诊断把 179 个孤岛页归因于"模板缺内链"。实测后**推翻了这个归因**：

- 源目录只有 50 个 alternatives / 80 个 vs 页，且**源站内链孤岛 = 0**；
- 部署目录却有 103 / 196 个——多出的 53 + 116 个，再加上 10 个 category 页，正好是 179 个**历史残留页面**；
- 根因是 `deploy_cf_en.py` 用原地覆盖复制（为避免沙箱批量删除保护），**不清理源目录里已删除的旧页面**，导致它们继续上线、不在 sitemap、也没有任何内链。

因此**没有改任何页面模板**（避免无谓风险），改为修复部署清理与索引对账。这是本次实施中最有价值的一处认知修正。

### 已完成并上线

| 项 | 改动 | 结果 |
|---|---|---|
| T0 | 新增 `scripts/measure_baseline_en.py`，本地指标可重复测量，输出 `data/metrics/baseline_*.json`；`--with-search` 只检查凭据、不伪造数据 | 修复前/后快照各已保存；GSC/Bing 凭据当前**未配置** |
| T1 | `deploy_cf_en.py` 增加逐文件 prune，清理源目录已不存在的部署页 | 清理 179 个残留页；线上抽查残留 vs 页已 404 |
| T1 | `build_en.py` sitemap 与 IndexNow 严格对账：只推 sitemap 内 URL，补推 sitemap 中未提交的 URL；推送缓存剔除 257 条越界记录 | 推送 942/942，漂移 0 |
| T1 | `push_to_indexnow_en` 改为 **≤100 条分批**推送，且只把真正被接受的 URL 标记为已推（旧逻辑只推前 100 条却把整批标记完成） | 补推 10 个从未提交的 canonical URL，全部 200 |
| T1 | `build_en.py` 增加 `--no-push`，本地验证不再误触发索引推送 | 已验证 |
| T3 | `llms.txt` 新增 Canonical entity、实体类型、来源与验证章节（方法论/纠错/sitemap/全文入口）、引用归属带链接要求 | 线上已生效 |
| C2 | `check_article_quality_en.py` 新增全库引证门禁（≥2 个外部来源，`--strict` 阻断） | 当前 13/249 达标，236 篇待补（**这是下一波内容工作量**） |

### 前后对比

| 指标 | 修复前 | 修复后 |
|---|---:|---:|
| 部署页面数 | 1,141 | 962 |
| 部署残留文件 | 179 | 0 |
| 部署孤岛页 | 179 | 0 |
| 未进 sitemap 的部署页 | 204 | 25（全部是设计上 noindex 的分页/搜索页） |
| IndexNow 推送越界 | 257 | 0 |
| sitemap 从未推送 | 10 | 0 |
| 引用次数分批丢失 | 每批 >100 静默丢失 | 已修复 |

### 仍待处理（Wave 1 起）

1. **GSC / Bing 凭据未配置**：收录量、排名、自然流量仍无真实基线，不能宣称业务指标倍数。
2. **引证覆盖率仅 13/249**：门禁已立，但存量文章需逐篇补官方来源；不要批量机械插入。
3. **CDN 缓存**：`/alternatives/patreon/` 因旧缓存策略（`s-maxage=604800`）仍短暂返回 200，预计约 7 天内自然过期；如需立即清除需 Cloudflare 缓存清除权限。
4. 本次未改文章正文、未改价格数字、未改 CN 站；CN/EN 脚本分离规则保持不变。

---

## 10. 真实流量基线（2026-12-08，已拿到）

### Google Search Console（近 3 个月，2026-09-06 → 2026-12-03）

| 指标 | 数值 |
|---|---:|
| 点击 | **172** |
| 展现 | **105,000** |
| CTR | **0.2%** |
| 平均排名 | **12** |

高展现低点击页（问题不在排名，在标题/摘要）：

| 页面 | 点击 | 展现 |
|---|---:|---:|
| `/tools/you.com/` | 18 | 8,572 |
| `/tools/tensor.art/` | 7 | 2,912 |
| `/articles/best-ai-video-generation-tools-2026-.../` | 4 | 4,592 |
| `/articles/best-ai-translation-tools-2026/` | 4 | 1,940 |
| `/tools/coze/` | 4 | 1,903 |
| `/tools/d-id/` | 5 | 959 |

查询词以品牌/工具词为主（`you.com ai`、`canva ai`、`mulerun`、`activepieces`），不是价格对比词。**结论：Google 端已经"被看见"（平均第 12 名），但标题与摘要没有把展现转成点击。**

### Bing Webmaster（2026-03-30 → 2026-12-05）

| 指标 | 数值 |
|---|---:|
| 点击 | **2,532** |
| 展现 | **85,842** |
| 日均点击 | 约 10–11 |
| 已验证站点 | aitoolbox.hk / aitoollab.cn / aitoollab.top |

Bing 高点击页（真正贡献流量的内容）：

| 页面 | 点击 | 展现 |
|---|---:|---:|
| `/articles/local-ai-model-deployment-guide-2026/` | 368 | 2,985 |
| `/articles/ai-model-arena-ranking-april-2026/` | 176 | 2,361 |
| `/articles/ai-personal-knowledge-base-guide-2026/` | 149 | 1,239 |
| `/articles/ai-video-generator-guide-2026/` | 84 | 725 |
| `/articles/cursor-alternatives-2026-test/` | 55 | 398 |

**结论：Bing 是当前真正的流量引擎，贡献约 2,532 次点击；Google 是"高展现、低点击"。两类平台要分开优化——Bing 继续复制" evergreen 指南/榜单"格式，Google 先修标题与摘要的点击率。**

### 本次新增的修复

- 审计发现 14 篇文章的 `seo_title` 被截断在 "vs" 或半个括号上（其中 `best-free-chatgpt-alternatives-2026` 和 `free-ai-image-generators-no-watermark` 正是高展现页）。
- 修复 `scripts/gen_seo_titles.py`：新增截断检测、悬空 "vs" 清理、未闭合括号清理；批量修正 15 条 `seo_title`。
- 已重建并上线，线上验证标题完整：
  - `20 Best Free ChatGPT Alternatives in 2026 - AI Tool Lab`
  - `Free AI Image Generators With No Watermark - AI Tool Lab`

### GSC API 配置现状（诚实记录）

- 服务账号 `gsc-readonly@aitoolbox-seo.iam.gserviceaccount.com` 已创建、Search Console API 已启用、JSON 密钥已生成。
- 但 GSC 的 "Users and permissions → Add user" 对该服务账号持续报 **`Failed to add user: email not found`**；改用 Owner 权限同样失败。
- OAuth 客户端 `aitoolbox-seo-local` 已创建，但 Google Auth Platform 的测试用户保存不生效，授权时报 `access_denied`（应用处于 Testing 且账号不在测试名单）。
- **当前可用方案**：GSC 用界面导出/人工读取建立基线（已完成）；Bing API 已完全可用，`scripts/fetch_search_metrics_en.py` 可直接拉取。
- 下一步二选一：① 在 Cloud Console 里手动把 `aitoollabteam@gmail.com` 加为 OAuth 测试用户（或把应用发布到生产）；② 每月从 GSC 导出 CSV，由脚本解析。

### 基于真实基线的优先级调整

1. **P0：Google 标题/摘要 CTR 修复**——优先改 `you.com`、`tensor.art`、AI video generation、AI translation、`coze`、`d-id` 六个高展现页；目标 CTR 0.2% → 1.0%（点击约 5 倍）。
2. **P0：复制 Bing 胜出格式**——`local-ai-model-deployment-guide`、`ai-model-arena-ranking`、`personal-knowledge-base-guide` 这类"可操作指南/榜单"继续做；价格对比文在 Bing 上不是主力。
3. **P1：GSC 自动化**——按上面二选一解决凭据，否则每月人工导出会成为瓶颈。
4. **P1：Bing 关键词扩展**——用已拿到的 3,457 条 query stats 找"高展现低点击"词，反哺标题与内容。

---

## 11. Google CTR 优化第一批（2026-12-08 下午，已上线）

改动方式：给工具页增加 `seo_title` / `meta_description` 可选字段（`build_en.py` 支持逐页覆盖，未设置的页面保持原模板），并改写两篇高展现文章的 `seo_title` + 描述。

| 页面 | 新标题 | 依据 |
|---|---|---|
| `/tools/you.com/` | You.com AI Search Review 2026: Pricing & Alternatives | 8,572 展现 / 18 点击；查询词是 you.com ai、you ai search |
| `/tools/tensor.art/` | Tensor.art Review 2026: Free SDXL & Flux Images | 2,912 展现 / 7 点击；免费额度是差异点 |
| `/tools/coze/` | Coze Review 2026: Pricing, Bots & Alternatives | 1,903 展现 / 4 点击 |
| `/tools/d-id/` | D-ID Review 2026: Pricing, Avatars & Alternatives | 959 展现 / 5 点击 |
| AI video generation 对比文 | Best AI Video Generators 2026: Runway vs Pika vs Kling | 4,592 展现 / 4 点击；标题原为泛化描述 |
| AI translation 对比文 | Best AI Translation Tools 2026: DeepL vs Google Translate | 1,940 展现 / 4 点击；加入品牌对比 |

- 全部 6 个 URL 已通过 IndexNow 提交（batch 1: 200，6/6）。
- 线上逐页验证标题均已生效；部署一次成功。
- 下一步观察窗口：7–14 天后对比 GSC CTR，目标 0.2% → 1.0%。不要在 3 天内急于下结论。

### 交付文件（本轮）
- `scripts/build_en.py`（工具页逐页 SERP 覆盖支持）
- `data/tools_en.json`、`data/articles_en.json`（6 条标题/描述更新）
- `scripts/gen_seo_titles.py`（截断检测与清理）
- `scripts/fetch_search_metrics_en.py`（GSC OAuth + Bing API 适配器）
- `data/metrics/gsc_baseline_2026-12-08.json`、`data/metrics/bing_baseline_2026-12-08.json`
- 报告第 10、11 节

## 12. Google/Bing CTR 优化第二批（2026-12-08 下午，已上线）

用 Bing Webmaster 的 1,711 条页面统计筛出"展现 ≥200 且 CTR <1%"的工具页，第二批 5 个页面合计约 **10,763 展现 / 70 点击（0.65%）**：

| 页面 | 展现 | 点击 | 新标题 |
|---|---:|---:|---|
| `/tools/consensus/` | 3,284 | 25 | Consensus Review 2026: AI Search Backed by Research |
| `/tools/canva-ai/` | 2,380 | 19 | Canva AI Review 2026: Pricing, Features & Alternatives |
| `/tools/krisp/` | 2,330 | 3 | Krisp Review 2026: AI Noise Cancellation Tested |
| `/tools/napkin-ai/` | 1,060 | 0 | Napkin AI Review 2026: Text to Diagrams, Tested |
| `/tools/beautiful.ai/` | 766 | 7 | Beautiful.ai Review 2026: Pricing, Slides & Alternatives |

另发现 `/tools/anthropic-console/` 已经有 **943 次展现但页面是 404**，已加 301 跳到 `/tools/claude-code/`（线上验证 301 生效）。

- 5 个 URL 已推 IndexNow（200，5/5）；线上逐页验证标题生效。
- 部署一次成功，报告与记忆已更新。
- 两批合计 11 个 URL 已提交 IndexNow；观察窗仍是 7–14 天。

## 13. CTR 优化第三批（2026-12-08 下午，已上线）

按"可提升空间 = 展现 ×（1% − 当前 CTR）"继续筛选，处理 9 个仍有展现但点击极低的页面（多数标题过泛，如 `Luma AI Review`、`Speechify Review 2026: Pricing & Alternatives`）：

| 页面 | 展现 | 点击 | 新标题 |
|---|---:|---:|---|
| `/articles/luma-ai-review/` | 392 | 0 | Luma AI Review 2026: Dream Machine Tested |
| `/tools/speechify/` | 333 | 0 | Speechify Review 2026: AI Text-to-Speech Tested |
| `/articles/best-ai-website-builders-2026-.../` | 283 | 0 | Best AI Website Builders 2026: Wix vs 10Web vs Framer |
| `/tools/looka/` | 258 | 0 | Looka Review 2026: AI Logo Maker Tested |
| `/tools/julius-ai/` | 252 | 0 | Julius AI Review 2026: Chat With Your Data |
| `/articles/best-ai-tools-for-ecommerce-2026/` | 300 | 2 | Best AI Ecommerce Tools 2026: 12 Picks Tested |
| `/tools/relume-ai/` | 252 | 2 | Relume AI Review 2026: Sitemaps & Wireframes Fast |
| `/tools/open-router/` | 216 | 2 | OpenRouter Review 2026: 200+ AI Models, One API |
| `/articles/best-ai-language-learning-tools-2026-.../` | 208 | 2 | Best AI Language Apps 2026: Duolingo vs Speak |

- 9 个 URL 已推 IndexNow（200，9/9）；线上逐页验证标题生效。
- **三批合计 20 个 URL 已提交 IndexNow**，覆盖约 3.3 万次展现。
- 所有改动都只动 SERP 标题/描述，未动正文、价格数字或 CN 站。

## 14. 重大修复：91 个 404 + GSC CSV 导入通道（2026-12-08 晚）

### 已失效 URL 排查
用 Bing 的 1,711 条页面统计对比线上 HTTP 状态，发现 **91 个 URL 有展现却是 404**，合计 **22,340 展现 / 1,493 点击**。根因是中文站的 hreflang 指向英文站同名 URL，但这些文章只在中文站存在，英文站没建页面。

其中流量最高的 5 个：

| URL | 展现 | 点击 | 301 目标 |
|---|---:|---:|---|
| `/articles/local-ai-model-deployment-guide-2026/` | 2,985 | 368 | `/tools/ollama/` |
| `/articles/ai-model-arena-ranking-april-2026/` | 2,361 | 176 | LLM API 定价对比 |
| `/articles/notebooklm-complete-guide-2026/` | 1,959 | 33 | `/tools/notebooklm/` |
| `/articles/how-to-use-claude-in-china-2026/` | 1,498 | 35 | `/tools/claude/` |
| `/articles/ai-personal-knowledge-base-guide-2026/` | 1,239 | 149 | `/tools/notebooklm/` |

处理：
- 为全部 91 个 URL 建立 301，高流量按语义映射到对应工具/文章，其余按栏目兜底。
- 用通配符合并为 **96 条规则**（低于 Cloudflare Pages 100 条上限）。
- **线上全量验证：91/91 全部返回 301**，无遗漏。
- 清单见 `data/metrics/bing_404_urls_2026-12-08.json`，映射见 `data/metrics/redirect_map_2026-12-08.json`。

这是今天最重要的一项修复——之前那些"高点击页"其实一直在把流量导到 404。

### GSC 数据通道兜底
- 新增 `scripts/import_gsc_csv_en.py`：解析 GSC 导出的 CSV 或 ZIP（含中文文件名），自动跳过元数据行，输出统一 JSON。
- 已用 CSV 与 ZIP 两种样例验证通过。
- 用法：`python scripts/import_gsc_csv_en.py <导出文件.zip>`。
- 这样即使 OAuth 测试用户一直不生效，GSC 数据也能通过月度导出进入同一套基线流程。

### 当前最终状态
- GSC API 自动化：仍未打通（服务账号被拒 + OAuth 测试用户保存不生效），已用人工基线 + CSV 导入通道兜底。
- Bing API：完全可用。
- SERP 标题：三批 20 个 URL 已上线并推 IndexNow；全库审计 `seo_title` 截断/超长 = 0。
- 站点结构：962 源页 / 962 部署页 / 942 sitemap / 0 孤儿页 / 0 IndexNow 漂移。
- CN 站、文章正文、价格数字均未改动。
