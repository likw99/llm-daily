# 🔍 LLM DAILY
## Your Daily Briefing on Large Language Models
**December 20, 2026**

# HIGHLIGHTS

- **Anthropic's research restrictions are under scrutiny:** TechCrunch asks whether the limits are meant to improve AI safety or to slow down competitors, and Anthropic says it expects the approach to be unpopular.
- **ClinTRACE benchmarks clinical reasoning as evidence arrives:** The benchmark tests whether LLMs update their reasoning step by step, using traces from live multi-expert discussions, rather than only predicting a final diagnosis.
- **DP-ZAO targets private LLM fine-tuning:** This differentially private, zeroth-order adaptive optimizer aims to reduce the utility loss that noise injection usually causes when fine-tuning language models on sensitive data.

---

# BUSINESS

## Market Analysis

- **[Is Anthropic restricting AI research for safety — or to 'kneecap' its competitors?](https://techcrunch.com/2026/12/19/is-anthropic-restricting-ai-research-for-safety-or-to-kneecap-its-competitors/)** (2026-12-19) – TechCrunch asks whether Anthropic's restrictions on AI research are meant to improve safety or to hold back rivals. Anthropic said, "We expect this approach to be unpopular."
  - Source: TechCrunch AI (By Anthony Ha)
  - Categories: AI, Government & Policy, Anthropic, Claude

---

# TECHNOLOGY

## Open Source Projects

- **[Shubhamsaboo/awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps)** – A free, open-source collection of 100+ AI agents, agent skills, and RAG apps.
  - Language: Python
  - Stars: 148,620 (+111 today); Forks: 21,937
- **[openbq-org/OpenBB](https://github.com/openbq-org/OpenBB)** – An open data platform for analysts, quants, and AI agents.
  - Language: Python
  - Stars: 76,624 (+78 today); Forks: 8,034
- **[CherryHQ/cherry-studio](https://github.com/CherryHQ/cherry-studio)** – An AI workspace for models, agents, and productivity.
  - Language: TypeScript
  - Stars: 54,588 (+40 today); Forks: 5,418

---

# RESEARCH

## Paper of the Day

- **[ClinTRACE: Benchmarking Clinical Reasoning as Evidence Accumulates](https://arxiv.org/abs/2612.29148v1)** (2026-12-17)
  - Authors: Zhiwen You, Austin C. Rezigh, Zihui Yun, Alec B. Rezigh, Saman Nematollahi, Yue Guo
  - Why it matters: It tests whether LLMs reason and adapt as clinical evidence arrives, rather than only predicting a final diagnosis. That is closer to how decision support would actually be used.
  - Key findings: The benchmark is built from live, multi-expert discussions and pairs expert reasoning traces with the evidence available at each stage. The source excerpt is truncated before reporting model results.

## Notable Research

- **[DP-ZAO: Differentially Private Zeroth-Order Adaptive Optimization for Fine-Tuning LLMs](https://arxiv.org/abs/2612.28713v1)** (2026-12-17)
  - Primary author: Yujie Ying
  - Proposes an adaptive, differentially private zeroth-order optimizer for fine-tuning LLMs, targeting the utility loss from noisy zeroth-order gradients combined with DP noise.
- **[When Tone Matters: On the Fairness of LLM-Based Evaluation under Semantic Invariance](https://arxiv.org/abs/2612.29021v1)** (2026-12-17)
  - Primary author: Zhuotao Lian
  - Examines whether LLM-based evaluators give different scores to responses that differ only in tone while keeping the same meaning.
- **[Omni-PsyBench: Benchmarking Counseling Competence of Text and Speech Language Models over Multi-Session Counseling](https://arxiv.org/abs/2612.28948v1)** (2026-12-17)
  - Primary author: Shihao Xu
  - Introduces a benchmark for evaluating text and speech language models on counseling competence across multi-session conversations.
- **[EarthDataBench: Benchmarking LLM Agents for Long-Horizon Scientific Data Production](https://arxiv.org/abs/2612.29183v1)** (2026-12-17)
  - Primary author: Hao Chen
  - Offers 40 executable, paper-derived tasks across seven Earth-science topics to test whether LLM agents can produce research-quality scientific data products.

---

## Sources & method

Unavailable today: Product Hunt, VentureBeat, Sequoia, Hugging Face.
Sections left out: Products (no data).
Written by anthropic/claude-haiku-5.5 (openai) in 4 calls, 9,666 input and 4,349 output tokens.
Every item links to its source. Code: https://github.com/likw99/llm-daily
