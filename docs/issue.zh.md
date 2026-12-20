# 🔍 LLM DAILY
## 大模型每日简报
**2026年12月20日**

# 今日要点

- **Anthropic的研究限制受到审视：** TechCrunch追问，这些限制是为了提升AI安全，还是为了拖慢竞争对手；Anthropic表示，它预计这一做法会不受欢迎。
- **ClinTRACE在证据逐步出现时评测临床推理：** 该基准测试利用实时多专家讨论中的推理轨迹，检验大模型能否随证据逐步更新推理过程，而不只是预测最终诊断。
- **DP-ZAO面向私有大模型微调：** 这是一种差分隐私零阶自适应优化器，旨在减少在敏感数据上微调语言模型时，噪声注入通常带来的效用损失。

---

# 商业

## 市场分析

- **[Is Anthropic restricting AI research for safety — or to 'kneecap' its competitors?](https://techcrunch.com/2026/12/19/is-anthropic-restricting-ai-research-for-safety-or-to-kneecap-its-competitors/)**（2026-12-19）– TechCrunch追问，Anthropic对AI研究的限制是为了提升安全，还是为了牵制竞争对手。Anthropic表示："We expect this approach to be unpopular."
  - 来源：TechCrunch AI（作者：Anthony Ha）
  - 分类：AI、政府与政策、Anthropic、Claude

---

# 技术

## 开源项目

- **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** – 一个免费开源的合集，包含100余个AI智能体、智能体技能和RAG应用。
  - 语言：Python
  - Stars：148,620（今日新增111）；Forks：21,937
- **[openbq-org/OpenBB](https://github.com/openbq-org/OpenBB)** – 面向分析师、量化研究员和AI智能体的开放数据平台。
  - 语言：Python
  - Stars：76,624（今日新增78）；Forks：8,034
- **[CherryHQ/cherry-studio](https://github.com/CherryHQ/cherry-studio)** – 面向模型、智能体与生产力的AI工作台。
  - 语言：TypeScript
  - Stars：54,588（今日新增40）；Forks：5,418

---

# 研究

## 今日论文

- **[ClinTRACE: Benchmarking Clinical Reasoning as Evidence Accumulates](https://arxiv.org/abs/2612.29148v1)**（2026-12-17）
  - 作者：Zhiwen You, Austin C. Rezigh, Zihui Yun, Alec B. Rezigh, Saman Nematollahi, Yue Guo
  - 重要性：它检验大模型在临床证据逐步出现时能否推理并调整判断，而不只是预测最终诊断。这更接近决策支持系统的实际使用方式。
  - 主要发现：该基准由实时多专家讨论构建，将专家推理轨迹与每个阶段可用的证据配对。原始摘录在报告模型结果之前被截断。

## 值得关注的研究

- **[DP-ZAO: Differentially Private Zeroth-Order Adaptive Optimization for Fine-Tuning LLMs](https://arxiv.org/abs/2612.28713v1)**（2026-12-17）
  - 第一作者：Yujie Ying
  - 提出一种用于大模型微调的自适应差分隐私零阶优化器，针对带噪零阶梯度与差分隐私噪声叠加所造成的效用损失。
- **[When Tone Matters: On the Fairness of LLM-Based Evaluation under Semantic Invariance](https://arxiv.org/abs/2612.29021v1)**（2026-12-17）
  - 第一作者：Zhuotao Lian
  - 研究基于大模型的评估器，在语义相同、仅语气不同的回答之间是否会给出不同分数。
- **[Omni-PsyBench: Benchmarking Counseling Competence of Text and Speech Language Models over Multi-Session Counseling](https://arxiv.org/abs/2612.28948v1)**（2026-12-17）
  - 第一作者：Shihao Xu
  - 提出一个基准，用于评估文本与语音语言模型在多轮咨询对话中的咨询能力。
- **[EarthDataBench: Benchmarking LLM Agents for Long-Horizon Scientific Data Production](https://arxiv.org/abs/2612.29183v1)**（2026-12-17）
  - 第一作者：Hao Chen
  - 提供40个可执行的、源自论文的任务，覆盖七个地球科学主题，用于检验大模型智能体能否生产达到研究质量的科学数据产品。

---

## 来源与方法

今日不可用：Product Hunt、VentureBeat、Sequoia、Hugging Face。
因数据缺失而省略的板块：产品。
由 anthropic/claude-haiku-5.5（openai）完成，共4次调用，输入9,666个token，输出4,349个token。
每条内容均附有来源链接。代码：https://github.com/likw99/llm-daily
