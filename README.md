<div align="center">

# Hi, I'm Reinaldo Inacio

**AI Platform, MLOps & Cloud/SRE/FinOps Engineer**
Building production-grade **Microsoft Azure AI** and **NVIDIA AI** architectures, open-source tooling, and technical community guides from Brazil.

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Reinaldo%20Inacio-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/reinaldoinacio/)
[![LinkedIn Newsletter](https://img.shields.io/badge/Newsletter-Azure%20%26%20NVIDIA%20AI-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/newsletters/azure-nvidia-ai-engineering-7534813328578076672/)
[![Hashnode Blog](https://img.shields.io/badge/Blog-Hashnode-2962FF?style=for-the-badge&logo=hashnode&logoColor=white)](https://azure-nvidia-ai.hashnode.dev/)
[![Portal MBC](https://img.shields.io/badge/Live%20on%20Azure-Portal%20MBC-0078D4?style=for-the-badge&logo=microsoftazure&logoColor=white)](https://brasilconhece.com.br/)
[![Community Log](https://img.shields.io/badge/Community-Activity%20Log-76B900?style=for-the-badge&logo=github&logoColor=white)](https://github.com/ReiJr/blog-azure-nvidia-ia/blob/main/docs/MVP_ACTIVITY_LOG.md)

</div>

---

### Core Focus

- **Microsoft Foundry & Multi-Agent Control Planes:** Zero-API-key Entra ID RBAC architectures, private MCP tool servers on Azure Container Apps, Human-in-the-Loop (HITL) risk gates, and OpenTelemetry LLMOps.
- **AKS, KAITO & NVIDIA GPU FinOps:** Declarative open-weight LLM inference (`vLLM`) on Azure Kubernetes Service, NVIDIA DCGM + Azure Managed Prometheus/Grafana observability, MIG/Time-Slicing, and automated GPU cost governance.
- **Open Agentic Ecosystem (`azd`, MCP & Agent Skills):** Cross-agent skills (`agentskills.io`), Python MCP servers, and reusable Azure Developer CLI (`azd`) Bicep templates built for real-world production teams.

---

### Upstream Open Source Contributions

| Project | Contribution | Status | Highlights |
| :--- | :--- | :---: | :--- |
| **`NVIDIA/skills`** | [PR #1103](https://github.com/NVIDIA/skills/pull/1103) | **Merged** | Added verified installation docs for Gemini CLI and Google Antigravity (`skills` CLI) across `README.md` and `docs/advanced-install.mdx`. |
| **`Azure/awesome-azd`** | [PR #1170](https://github.com/Azure/awesome-azd/pull/1170) | **Merged** | Official inclusion of `azd-aks-kaito-finops-starter` in the Microsoft Awesome AZD gallery (live-tested end-to-end with `azd up`/`azd down` and Microsoft QA sign-off). |
| **`microsoft/skills`** | [PR #555](https://github.com/microsoft/skills/pull/555) | **Open** | Fixed swapped `row_window_session()` arguments and duplicate `SessionStart` (`SEM0034`) errors in the official KQL skill, verified live in Azure Monitor Log Analytics. |
| **`microsoft/skills`** | [PR #556](https://github.com/microsoft/skills/pull/556) | **Open** | Fixed broken relative workflow and onboarding template links in `skill-creator`, `wiki-onboarding`, and `README.md`. |
| **`kaito-project/kaito-cookbook`** | [PR #15](https://github.com/kaito-project/kaito-cookbook/pull/15) / [Issue #14](https://github.com/kaito-project/kaito-cookbook/issues/14) | **Open** | End-to-end AKS KAITO + NVIDIA DCGM + Azure Managed Prometheus + Grafana + `vLLM` KV-Cache FinOps observability recipe. |
| **`NVIDIA/skills`** | [Issue #1104](https://github.com/NVIDIA/skills/issues/1104) | **Open** | RFC proposing automated plugin manifest generation for Google Antigravity and Gemini CLI in `build-plugins.py`. |

---

### Featured Open Source Projects

| Repository | Stack | What It Solves |
| :--- | :--- | :--- |
| **[`ReiJr/azd-aks-kaito-finops-starter`](https://github.com/ReiJr/azd-aks-kaito-finops-starter)** | `azd`, Bicep, AKS, KAITO, Grafana | One-command Bicep starter template provisioning AKS + KAITO add-on + Managed Prometheus (DCGM keep-list) + Managed Grafana with automatic RBAC and GPU FinOps alert rules. |
| **[`ReiJr/azure-gpu-finops-mcp`](https://github.com/ReiJr/azure-gpu-finops-mcp)** | Python, MCP, Azure Retail Prices API | Model Context Protocol server querying live Azure GPU PayG/Spot pricing, auditing DCGM + `vLLM` KV-Cache utilization, and generating AKS/KAITO/MIG manifests. |
| **[`ReiJr/azure-nvidia-ai-skills`](https://github.com/ReiJr/azure-nvidia-ai-skills)** | `agentskills.io`, Cross-Agent Plugin | Open Agent Skills pack uniting Microsoft Azure AI and NVIDIA (`aks-nvidia-gpu-finops`, `foundry-nvidia-nim`, `aks-agent-zero-trust`) for GitHub Copilot, Antigravity, Gemini CLI, and Claude Code. |
| **[`ReiJr/brasil-economia`](https://github.com/ReiJr/brasil-economia)** | Microsoft Foundry, Bicep, ACA, SWA, MCP | Production civic data portal ([brasilconhece.com.br](https://brasilconhece.com.br/)) running on Azure with a private multi-agent Foundry Control Plane, Entra ID RBAC, HITL approvals, and FinOps-first scale-to-zero design. |
| **[`ReiJr/blog-azure-nvidia-ia`](https://github.com/ReiJr/blog-azure-nvidia-ia)** | Markdown, Python, K8s, GitHub Actions | Technical series repository for *Azure & NVIDIA AI Engineering* with reproducible labs, PromQL/Grafana assets, and automated Hashnode/RSS workflows. |

---

### Technical Stack

| Domain | Technologies |
| :--- | :--- |
| **Microsoft Azure & AI** | Microsoft Foundry (AI Foundry), Azure OpenAI, AKS, KAITO, Azure Container Apps, Azure AI Search, Entra ID RBAC, Azure Monitor, Managed Prometheus & Grafana, Bicep, `azd` |
| **NVIDIA AI Ecosystem** | NVIDIA NIM, Nemotron, OpenShell, GPU Operator, DCGM Exporter, MIG / Time-Slicing, `vLLM`, TensorRT-LLM |
| **Platform, SRE & FinOps** | Kubernetes, Cilium, KEDA, Karpenter / NAP, Terraform, GitHub Actions, OpenTelemetry, Application Insights, Azure Retail Prices API |
| **Engineering & Agentic** | Python, Model Context Protocol (MCP), Agent Skills (`agentskills.io`), Multi-Agent Orchestration, HITL Governance |

---

### Latest Articles (`Azure & NVIDIA AI Engineering`)

Technical deep dives with reproducible code, architecture diagrams, and real Azure benchmarks (Portuguese and English special editions):

<!-- HASHNODE-POSTS:START -->
- [Do Lab à Produção no Azure: Control Plane Multi-Agente no Microsoft Foundry com MCP Privado, HITL, Zero API Keys e FinOps (~R$ 15/mês)](https://azure-nvidia-ai.hashnode.dev/foundry-control-plane-multiagente-mcp-privado-hitl-finops) (2026-12-28)
- [AKS + KAITO vs. NVIDIA GPU Operator: FinOps de GPUs, MIG/Time-Slicing e Observabilidade DCGM na prática](https://azure-nvidia-ai.hashnode.dev/aks-kaito-vs-nvidia-gpu-operator-finops-de-gpus-mig-time-slicing-e-observabilidade-dcgm-na-pr-tica) (2026-12-15)
- [NVIDIA OpenShell e Nemotron no Microsoft Foundry: segurança Zero-Trust para agentes autônomos em produção](https://azure-nvidia-ai.hashnode.dev/nvidia-openshell-e-nemotron-no-microsoft-foundry-seguran-a-zero-trust-para-agentes-aut-nomos-em-produ-o) (2026-12-09)
- [Microsoft Foundry na prática: da plataforma aos Hosted Agents (Serverless vs. AKS) e o potencial do Azure Catalyst](https://azure-nvidia-ai.hashnode.dev/microsoft-foundry-na-pr-tica-da-plataforma-aos-hosted-agents-serverless-vs-aks-e-o-potencial-do-azure-catalyst) (2026-12-07)
- [Hello, World! Bem-vindo à série Azure & NVIDIA AI Engineering (começando por NIM no Azure AI Foundry)](https://azure-nvidia-ai.hashnode.dev/hello-world-bem-vindo-s-rie-azure-nvidia-ai-engineering-come-ando-por-nim-no-azure-ai-foundry) (2026-12-05)
<!-- HASHNODE-POSTS:END -->

- **English Special Edition:** [Building Open Agent Skills for Microsoft Azure AI + NVIDIA (Antigravity, Gemini CLI & Demos)](https://lnkd.in/p/dkWWGU-9)

---

<div align="center">
<sub>Open to technical collaborations, community talks/demos, and discussions around Microsoft Azure AI, Kubernetes/AKS, FinOps, and NVIDIA AI infrastructure.</sub>
</div>
