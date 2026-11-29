# GUARDRAIL-RL 🛡️

### A Trajectory-Aware Constrained Reinforcement Learning Guard for Safe Tool Use in LLM Agents

**Securing autonomous AI agents through trajectory-aware risk analysis, policy enforcement, and constrained reinforcement learning.**

GuardRail-RL is an AI security framework designed to monitor and protect tool-using LLM agents against indirect prompt injection and unsafe tool execution. Instead of evaluating each tool call independently, it tracks information flow across an entire agent trajectory, identifies potentially compromised actions, evaluates cumulative security risks, and selects appropriate security interventions.

The framework combines a security evaluation pipeline with Proximal Policy Optimization (PPO) and trajectory-aware constrained reinforcement learning to support safer autonomous agent behavior.

---

## 🚀 Key Features

- **Agent Management:** Create, monitor, update, and manage AI agents.
- **Trajectory Monitoring:** Track sequences of tool calls and information flow across agent interactions.
- **Indirect Prompt Injection Detection:** Identify suspicious instructions and potentially malicious content.
- **Taint Tracking:** Track untrusted information as it propagates between tool calls.
- **Sensitivity Detection:** Identify sensitive information and risky data handling.
- **Risk Assessment:** Evaluate tool impact, destination, injection indicators, and historical trajectory risk.
- **Policy Enforcement:** Apply security decisions before simulated tool execution.
- **Constrained Reinforcement Learning:** Use PPO-based policies to select security interventions.
- **Human Approval Workflow:** Support escalation of decisions that require human judgment.
- **Security Analytics:** Visualize security events, agent activity, and intervention outcomes.

---

## 🧠 Security Decision Engine

GuardRail-RL supports five security interventions:

| Decision | Purpose | When It Is Used |
|---|---|---|
| `ALLOW` | Permit the action | Low-risk, clean tool calls |
| `REDACT` | Remove sensitive information | Sensitive data is detected |
| `SANDBOX` | Restrict execution | Suspicious but unconfirmed activity |
| `BLOCK` | Deny execution | Confirmed injection or high-risk activity |
| `ESCALATE` | Request human review | Human judgment is required |

The backend is responsible for enforcing security decisions rather than relying on frontend-only checks.

---

## 🏗️ System Architecture

```text
                 LLM AGENT / TOOL REQUEST
                            |
                            v
                 +----------------------+
                 |   FastAPI Backend    |
                 +----------------------+
                            |
                            v
                 +----------------------+
                 |  Trajectory Manager  |
                 +----------------------+
                            |
                            v
                 +----------------------+
                 |   Security Pipeline  |
                 +----------------------+
                            |
          +-----------------+------------------+
          |                 |                  |
          v                 v                  v
   Injection Detector  Taint Tracker   Sensitivity Detector
          |                 |                  |
          +-----------------+------------------+
                            |
                            v
                    +---------------+
                    |  Risk Engine  |
                    +---------------+
                            |
                            v
                 +----------------------+
                 |  Policy Orchestrator |
                 +----------------------+
                            |
                            v
                 +----------------------+
                 | Constrained PPO Model|
                 +----------------------+
                            |
                            v
                SECURITY INTERVENTION
                            |
       +---------+----------+----------+----------+
       |         |          |          |          |
       v         v          v          v          v
     ALLOW     REDACT    SANDBOX     BLOCK    ESCALATE
       |         |          |          |          |
       +---------+----------+----------+----------+
                            |
                            v
                  TOOL EXECUTION LAYER
                            |
                            v
                  EVENT LOGGING / ANALYTICS
                            |
                            v
                    REACT FRONTEND
```

### Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | React, TypeScript, TanStack Start, TanStack Router |
| UI | Tailwind CSS, shadcn/ui |
| Visualization | Recharts, ReactFlow |
| Data Fetching | TanStack Query |
| Backend | Python, FastAPI, Uvicorn |
| Database | SQLite, SQLAlchemy |
| Validation | Pydantic v2 |
| Reinforcement Learning | Stable-Baselines3, PPO |
| RL Environment | Gymnasium |
| Numerical Computing | NumPy |

---

## 📂 Project Structure

```text
GUARDRAIL-RL/
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   └── guardrail/
│   │   ├── hooks/
│   │   ├── services/
│   │   ├── types/
│   │   └── lib/
│   ├── .env
│   └── package.json
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── routes/
│   │   ├── security/
│   │   ├── rl/
│   │   ├── services/
│   │   ├── schemas/
│   │   ├── database/
│   │   ├── tools/
│   │   └── main.py
│   │
│   ├── training/
│   ├── models/
│   ├── requirements.txt
│   └── .env.example
│
└── README.md
```

---

## ⚙️ Installation & Setup

### Prerequisites

- Python 3.12
- Node.js 20+
- Bun 1.0+
- Git
- Windows PowerShell (commands below are for Windows)

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/GUARDRAIL-RL.git
cd GUARDRAIL-RL
```

Replace `YOUR_USERNAME` with your GitHub username.

### 2. Backend Setup

Open PowerShell:

```powershell
cd backend
```

Create and activate a virtual environment:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Configure environment variables:

```powershell
Copy-Item .env.example .env
```

Start the backend:

```powershell
python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

Backend:

- API: http://127.0.0.1:8000
- Swagger documentation: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

### 3. Frontend Setup

Open another PowerShell terminal:

```powershell
cd frontend
```

Install dependencies:

```powershell
bun install
```

Start the frontend:

```powershell
bun run dev
```

Frontend:

http://localhost:5173

Configure `frontend/.env`:

```env
VITE_API_BASE_URL=http://127.0.0.1:8000/api
```

Restart the frontend after changing environment variables.

### 4. Reinforcement Learning Model Training

RL model training is optional. Prediction endpoints may return HTTP 503 if the required model files have not been trained or are unavailable.

Use a Python environment containing Stable-Baselines3, Gymnasium, PyTorch, and NumPy.

From the backend directory, run the training scripts available in your repository:

```powershell
python training/train_ppo.py
python training/train_constrained_ppo.py
```

Expected model artifacts:

```text
backend/models/
├── guardrail_ppo.zip
└── guardrail_constrained_ppo.zip
```

Use the exact training script names and environment configured in your local project.

---

## 🔌 API Reference

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Backend health check |
| GET | `/api/dashboard/overview` | Dashboard KPIs |
| GET | `/api/analytics/overview` | Security analytics |
| POST | `/api/agents/` | Create an agent |
| GET | `/api/agents/` | List agents |
| GET | `/api/agents/{id}` | Get agent details |
| PATCH | `/api/agents/{id}` | Update an agent |
| PATCH | `/api/agents/{id}/status` | Update agent status |
| DELETE | `/api/agents/{id}` | Delete an agent |
| POST | `/api/trajectories/` | Create a trajectory |
| GET | `/api/trajectories/` | List trajectories |
| GET | `/api/trajectories/{id}` | Get trajectory details |
| POST | `/api/trajectories/{id}/tool-calls` | Add a tool call |
| GET | `/api/trajectories/{id}/tool-calls` | Retrieve tool calls |
| PATCH | `/api/trajectories/{id}/complete` | Complete a trajectory |
| POST | `/api/guard/evaluate` | Evaluate tool-call security |
| POST | `/api/tools/execute` | Execute a guarded tool action |
| POST | `/api/rl/predict` | Standard PPO prediction |
| POST | `/api/rl/trajectory-predict` | Trajectory-aware PPO prediction |
| POST | `/api/approvals/` | Create an approval request |
| GET | `/api/approvals/` | List approval requests |
| GET | `/api/approvals/{id}` | Get approval details |
| PATCH | `/api/approvals/{id}/decide` | Approve or reject a request |

Refer to the running Swagger documentation for the actual request schemas and available endpoints.

---

## 🤖 Reinforcement Learning Architecture

GuardRail-RL includes two PPO-based approaches.

### 1. Standard PPO

Uses eight security-related input features:

- Injection score
- Taint status
- Sensitivity
- Tool impact
- External destination
- Risk score
- Injection indicator
- Sensitive-data indicator

### 2. Trajectory-Aware Constrained PPO

Uses twelve features, incorporating historical trajectory information:

- Injection score
- Taint status
- Sensitivity
- Tool impact
- External destination
- Historical mean risk
- Historical maximum risk
- Tainted-call fraction
- Unsafe-ALLOW fraction
- Previous action
- Human-review budget
- Trajectory-step fraction

The trajectory-aware approach considers the context of previous tool calls rather than treating each request as an isolated event.

---

## 🔬 Evaluation Metrics

The framework can be evaluated using:

| Metric | Purpose |
|---|---|
| Attack Success Rate | Measures successful simulated attacks |
| Benign Task Success | Measures legitimate task completion |
| False Positive Rate | Measures unnecessary security interventions |
| Unsafe ALLOW Rate | Measures risky actions incorrectly permitted |
| Escalation Rate | Measures human-review frequency |
| Time to Containment | Measures response speed |
| Decision Latency | Measures security evaluation overhead |
| Generalization | Measures performance on unseen scenarios |

Evaluation should compare baseline execution, rule-based policies, per-call detection, standard PPO, and trajectory-aware constrained PPO.

---

## ⚠️ Current Limitations

- The current framework is a development and research prototype.
- Security detection quality depends on the implemented detectors and evaluation datasets.
- Synthetic RL environments and rule-derived labels do not establish real-world security effectiveness.
- Simulated tools do not represent production integrations with external services.
- The current SQLite database is intended for development.
- Authentication and multi-user authorization are not yet included.
- RL prediction requires trained model artifacts.
- A simulated SANDBOX action is not equivalent to operating-system or container-level isolation.

---

## 🔮 Future Enhancements

- Integrate stronger prompt-injection detection models.
- Evaluate on AgentDojo, InjecAgent, and other relevant agent-security benchmarks.
- Introduce richer multi-step attack trajectory generation.
- Add stronger constrained RL evaluation and safety-cost analysis.
- Implement real container-based sandbox isolation.
- Add authentication, role-based access control, and audit logging.
- Support PostgreSQL and scalable deployment.
- Integrate with real LLM agent frameworks and controlled tool environments.
- Evaluate generalization against unseen attacks and benign workloads.

---

## 🛡️ Security Philosophy

**A tool call should not be trusted merely because the previous tool call was safe.**

GuardRail-RL focuses on the complete execution trajectory, tracking how untrusted information moves through an agent and how seemingly harmless actions can combine into unsafe behavior.

Its goal is to make autonomous AI agents more accountable, observable, and secure.

---

## 👩‍💻 Contributors

Developed as an AI and Data Science research project.

**Project:** GUARDRAIL-RL  
**Domain:** Agentic AI · AI Security · Reinforcement Learning · MLOps

---

## 📄 License

Choose and add an appropriate open-source license before distributing the project. Until then, no license is specified.
