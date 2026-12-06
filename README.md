<div align="center">

<img src="assets/logo.png" alt="MAGA Logo" width="120" style="border-radius: 24px;" />

# MAGA · 章节助教

**以真实课件为依据的「软件体系结构」AI 伴学工作台**

*用软件体系结构的方法约束 AI，再用 AI 帮助大家学好软件体系结构*

<p>
  <a href="https://github.com/tianma-afk/MAGA/actions/workflows/ci.yml">
    <img src="https://img.shields.io/github/actions/workflow/status/tianma-afk/MAGA/ci.yml?style=flat-square&label=CI&color=347353" alt="CI Status" />
  </a>
  <img src="https://img.shields.io/badge/Python-3.11+-347353?style=flat-square&logo=python&logoColor=white" alt="Python 3.11+" />
  <img src="https://img.shields.io/badge/FastAPI-0.115+-28573d?style=flat-square&logo=fastapi&logoColor=white" alt="FastAPI" />
  <img src="https://img.shields.io/badge/React-19-52896a?style=flat-square&logo=react&logoColor=white" alt="React 19" />
  <img src="https://img.shields.io/badge/课程资料-7章%20·%20340页课件-347353?style=flat-square" alt="7 Chapters 340 Slides" />
  <img src="https://img.shields.io/badge/自动化测试-450+%20项通过-28573d?style=flat-square" alt="450+ Tests" />
</p>

</div>

---

## 为什么做

学习《软件体系结构》这门课时，大家常会遇到四个困扰：

1. **概念比较抽象**：质量属性、架构战术、设计视图停留在书本定义，落到具体系统里还是拿不准。
2. **中英文容易错位**：课程课件是英文的，平时用中文大白话提问，常和课件里的英文术语对不上。比如你想问“*怎么检测一个服务是不是还活着？*”，答案就在第 5 章第 17 页的 *Heartbeat*，按字面关键词搜索很难直接搜到。
3. **缺少决策推演练习**：课后想练手一个架构方案，很难找到一位随时结合课程知识给你追问和点评的助教。
4. **通用对话工具缺少出处**：直接问通用大模型，回答听起来流畅，却很难对应到课堂课件的具体章节与页码，复习时不好核对。

于是我们做了 **MAGA 章节助教**——把整套课程 7 章、340 页原版课件作为知识底座，让每一次讲解、自测和方案点评都有据可查。

---

## 做了什么

MAGA 把 **「学 · 测 · 练」** 放进同一个本地工作台：

| 模块 | 核心体验 | 你能得到什么 |
| :--- | :--- | :--- |
| **学 · 章节伴学** | 按章节主题大纲浏览课件，随时向 AI 助教提问并生成结构示意图 | **每条回答都附带真实课件页码**，点击引用直接弹窗对照原始课件，还支持全书跨章搜索 |
| **测 · 随堂自测** | 针对当前正在看的这一页课件，一键生成 3～5 道单选题 | 自动批改与逐题解析、自动归集错题本、支持“只练错题”和各章掌握度统计 |
| **练 · 架构实践** | 内置「校园活动报名」「在线考试」「图片素材检索」三大贴近实际的工程案例 | 由你先独立思考并提交设计方案与理由，AI 结合课件依据针对性追问（至多两轮），最后从需求理解、权衡取舍、容错演进等五个维度给出改进建议与参考思路 |

---

## 怎么做的

### 1. 用课程里的架构方法，来设计这个 AI 系统

我们把大语言模型看作一个“可能会超时、会偶尔输出格式错乱”的外部组件，把课堂学到的架构设计原则真正落在了代码里：

* **来源与内容双重校验**：AI 生成的回答和引用的页码，必须经过严格的结构校验与出处核对，确保引用的确实是本轮检索到的真实课件页。
* **多策略检索与平滑切换**：提供**标准检索**（默认，百毫秒级极速响应）、**AI 增强检索**与**混合语义检索**（融合关键词与语义向量）三种方式；当增强规划超时或遇到波动时，系统自动切换回标准检索继续作答，并在界面上清晰告知状态。
* **清晰的模块化边界**：核心业务统一通过同一个检索入口获取课件资料，后续调整检索算法或更换兼容的大模型服务商，都能局部平滑替换。

### 2. 六人六轮接力，人机协同推进

整个项目由团队 6 位成员分 **6 轮接力开发**，配合 AI 编程助手完成日常编码；团队成员负责拆解核心需求、设计对照实验、主持架构评估，并用实打实的证据敲定每一次技术选型：

* **默认速度与按需精度兼顾**：在 36 条真实提问的对照评测中，结合语义理解的**混合检索**找准率最高，但单次响应耗时约为标准检索的 22 倍；因此我们将毫秒级的**标准检索**设为默认体验，并把混合检索做成开关，按需一键开启。
* **四条工程约定贯穿全程**：每轮接力必交接文档、每项结论必附原始数据、每次合入必过自动化门禁、单个手写源码文件严控在 500 行以内。

---

## 做的效果如何

* **中文大白话也能精准找对英文课件**：在 36 条覆盖四类问法的对照评测中，开启混合检索后，前 5 条结果里找准目标课件页的比例从 **55.6% 提升至 94.4%**；开头提到的“*怎么检测服务是否还活着*”，从原本完全搜不到一跃成为第一候选页。
* **把思考空间还给学习者**：新版架构实践把早期“AI 替人写方案”调整为“人先做决策、AI 依课件追问”，首答与追问修正分开留存，形成完整的学习闭环。
* **工程质量经受持续验证**：后端单元测试、前端组件测试与浏览器端到端检查累计超过 **450 项**自动化测试护航，代码结构轻巧易读。
* **学以致用的实践样本**：从最初写下质量属性场景、挑选容错战术、绘制多视图、做架构权衡评估，到记录每次关键决策，我们亲手把《软件体系结构》整本教材的主线在项目里完整跑通了一遍。

---

## 快速体验

> 需要本地安装 **Python 3.11+** 和 **Node.js 22+**。

```powershell
# 1. 配置模型密钥（在 .env 中填写 LLM_API_KEY、LLM_BASE_URL 与 LLM_MODEL；启用混合检索可另填 JINA_API_KEY）
Copy-Item .env.example .env

# 2. 安装前后端依赖
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
npm --prefix web ci

# 3. 分别在两个终端启动前后端
.\.venv\Scripts\python -m uvicorn server.main:app --host 127.0.0.1 --port 8000
npm --prefix web run dev -- --port 5173
```

启动后在浏览器打开 `http://127.0.0.1:5173` 即可使用（离线状态下也能正常浏览课件、查看大纲与跨章搜索）。更多说明见 [启动文档](启动文档.md)、[功能与接口说明](docs/FEATURES_AND_INTERFACES.md) 与 [贡献指南](CONTRIBUTING.md)。

---

## 开发团队

感谢六轮接力中每一位成员的投入与协作：

<table>
  <tr>
    <td align="center" width="160">
      <a href="https://github.com/tianma-afk">
        <img src="https://avatars.githubusercontent.com/u/183824852?v=4" width="68" style="border-radius: 50%;" alt="tianma-afk" /><br />
        <sub><b>孙祥博</b></sub>
      </a><br />
      <sub><code>@tianma-afk</code></sub><br />
      <sub>R0 · 搭建对话与引用基线</sub>
    </td>
    <td align="center" width="160">
      <a href="https://github.com/Heathsoya">
        <img src="https://avatars.githubusercontent.com/u/177122884?v=4" width="68" style="border-radius: 50%;" alt="Heathsoya" /><br />
        <sub><b>胡浩建</b></sub>
      </a><br />
      <sub><code>@Heathsoya</code></sub><br />
      <sub>R1 · 自测搜索与自动测试</sub>
    </td>
    <td align="center" width="160">
      <a href="https://github.com/Irurian">
        <img src="https://avatars.githubusercontent.com/u/205499294?v=4" width="68" style="border-radius: 50%;" alt="Irurian" /><br />
        <sub><b>黄冠杰</b></sub>
      </a><br />
      <sub><code>@Irurian</code></sub><br />
      <sub>R2 · 术语对齐与断点续传</sub>
    </td>
    <td align="center" width="160">
      <a href="https://github.com/Jack200512">
        <img src="https://avatars.githubusercontent.com/u/72348294?v=4" width="68" style="border-radius: 50%;" alt="Jack200512" /><br />
        <sub><b>卢满江</b></sub>
      </a><br />
      <sub><code>@Jack200512</code></sub><br />
      <sub>R3 · 对照实验与架构评估</sub>
    </td>
    <td align="center" width="160">
      <a href="https://github.com/scutll">
        <img src="https://avatars.githubusercontent.com/u/181804332?v=4" width="68" style="border-radius: 50%;" alt="scutll" /><br />
        <sub><b>梅炫乐</b></sub>
      </a><br />
      <sub><code>@scutll</code></sub><br />
      <sub>R4 · 混合检索与案例实践</sub>
    </td>
    <td align="center" width="160">
      <a href="https://github.com/yjphh">
        <img src="https://avatars.githubusercontent.com/u/205521230?v=4" width="68" style="border-radius: 50%;" alt="yjphh" /><br />
        <sub><b>严嘉鹏</b></sub>
      </a><br />
      <sub><code>@yjphh</code></sub><br />
      <sub>R5 · 检索系统评测与体验</sub>
    </td>
  </tr>
</table>
