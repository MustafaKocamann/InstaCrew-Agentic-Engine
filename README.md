<p align="center">
  <img src="https://img.shields.io/badge/🚀-Instagram_Crew-blueviolet?style=for-the-badge&logoColor=white" alt="Instagram Crew"/>
</p>

<h1 align="center">🤖 Instagram Crew</h1>

<p align="center">
  <strong>AI-Powered Multi-Agent System for End-to-End Instagram Growth Automation</strong>
</p>

<p align="center">
  <em>From trend analysis to viral content — fully automated by a team of specialized AI agents.</em>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/CrewAI-Multi--Agent-FF6B6B?style=flat-square&logo=robot&logoColor=white" alt="CrewAI"/>
  <img src="https://img.shields.io/badge/Groq-LLaMA_3.1-00D4AA?style=flat-square&logo=lightning&logoColor=white" alt="Groq"/>
  <img src="https://img.shields.io/badge/Serper-Search_API-4285F4?style=flat-square&logo=google&logoColor=white" alt="Serper"/>
  <img src="https://img.shields.io/badge/License-MIT-green?style=flat-square" alt="MIT License"/>
</p>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Architecture](#-architecture)
- [Agent Roster](#-agent-roster)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Usage](#-usage)
- [Engineering Deep Dive](#-engineering-deep-dive)
- [Example Output](#-example-output-castles-in-germany)
- [License](#-license)

---

## 🎯 Overview

**Instagram Crew** is an agentic AI system that automates the entire Instagram content strategy workflow. Powered by the **CrewAI** framework and **Groq's blazing-fast LLaMA 3.1** model, it orchestrates a team of specialized AI agents that work together to:

1. 🔍 **Research** trending hashtags and viral content patterns
2. 📅 **Architect** a strategic 5-day content calendar
3. 🎨 **Generate** high-fidelity AI image prompts
4. ✍️ **Write** scroll-stopping captions with optimized CTAs

All in a single automated pipeline.

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🤖 **Multi-Agent Orchestration** | 4 specialized agents working in sequential harmony |
| ⚡ **Groq-Powered Speed** | Leverages LLaMA-3.1-8b-instant for rapid inference |
| 🔎 **Real-Time Research** | Custom Serper.dev integration with Google & Instagram dorking |
| 📊 **Trend Analysis** | Identifies high-velocity hashtags and viral content patterns |
| 📅 **Strategic Planning** | Generates themed 5-day content calendars |
| 🎨 **Visual Prompts** | Creates architectural prompts for DALL-E/Midjourney |
| ✍️ **Conversion Copy** | Writes CTAs and SEO-optimized hashtag blocks |
| 🛡️ **Rate Limit Management** | Custom callback mechanism for Groq Free Tier |

---

## 🏗️ Architecture

The system follows a **sequential processing** model where each agent builds upon the previous agent's output:

```mermaid
flowchart LR
    subgraph INPUT
        A[📝 User Input<br/>Niche + Topic]
    end
    
    subgraph AGENTS["🤖 AI Agent Pipeline"]
        B["🔍 Trend Analyst<br/>Research & Hashtags"]
        C["📅 Content Architect<br/>5-Day Calendar"]
        D["🎨 Visual Prompt Engineer<br/>AI Image Prompts"]
        E["✍️ Copywriter<br/>Captions & CTAs"]
    end
    
    subgraph OUTPUT
        F["📄 Final Strategy<br/>Ready-to-Execute Plan"]
    end
    
    A --> B
    B -->|"60s delay"| C
    C -->|"60s delay"| D
    D -->|"60s delay"| E
    E --> F
    
    style B fill:#FF6B6B,color:#fff
    style C fill:#4ECDC4,color:#fff
    style D fill:#45B7D1,color:#fff
    style E fill:#96CEB4,color:#fff
```

---

## 👥 Agent Roster

### 1. 🔍 Senior Instagram Trend Analyst
> **Role:** Intelligence Gathering Specialist

- Conducts deep-dive analysis of current Instagram trends
- Identifies high-velocity hashtags using Serper API
- Analyzes competitor hooks and engagement patterns
- Extracts viral content formats and aesthetic shifts

### 2. 📅 Lead Content Architect
> **Role:** Strategic Planning Expert

- Transforms raw research into actionable strategy
- Creates themed 5-day content calendars
- Defines strategic pillars: Awareness → Engagement → Conversion
- Ensures logical "story arc" throughout the week

### 3. 🎨 AI Visual Prompt Engineer
> **Role:** Creative Direction Specialist

- Crafts high-fidelity image prompts for AI generators
- Follows architectural prompt structure:
  - `[Subject] + [Environment] + [Lighting] + [Mood] + [Style]`
- Optimized for DALL-E, Midjourney, and Stable Diffusion

### 4. ✍️ Direct Response Copywriter
> **Role:** Conversion Optimization Expert

- Writes scroll-stopping captions with powerful hooks
- Creates compelling CTAs for maximum engagement
- Integrates SEO-friendly hashtag blocks
- Maintains brand voice consistency

---

## 🚀 Installation

### Prerequisites

- Python 3.11+
- Groq API Key ([Get one free](https://console.groq.com))
- Serper API Key ([Get one free](https://serper.dev))

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/instagram-crew.git
cd instagram-crew
```

### Step 2: Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
pip install crewai crewai-tools litellm langchain-community beautifulsoup4
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
SERPER_API_KEY=your_serper_api_key_here
```

---

## ⚙️ Configuration

### Agent Configuration (`config/agents.yaml`)

Define agent personas, goals, and backstories:

```yaml
market_researcher:
  role: "Senior Instagram Trend Analyst"
  goal: "Uncover viral trends and high-velocity hashtags"
  backstory: "Expert analyst with 10+ years in social media intelligence"
```

### Task Configuration (`config/tasks.yaml`)

Define task descriptions and expected outputs:

```yaml
market_research:
  description: "Analyze Instagram trends for {topic_of_the_week}"
  expected_output: "Structured trend report with hashtags and patterns"
```

---

## 🎮 Usage

### Run the Crew

```bash
python main.py
```

### Interactive Prompts

```
Enter the page description here: page of castles
Enter the topic of the week here: castles in germany
```

### Output Files

| File | Description |
|------|-------------|
| `market_research.md` | Trend analysis report |
| `final-content-strategy.md` | Complete content strategy |

---

## 🔧 Engineering Deep Dive

### Rate Limit Management Strategy

Groq's Free Tier has a **6,000 TPM (Tokens Per Minute)** limit. Our system handles this through a multi-layered approach:

#### 1. LiteLLM Retry Configuration

```python
import litellm

litellm.num_retries = 5      # Retry up to 5 times
litellm.retry_after = 15     # Wait 15 seconds between retries
```

#### 2. Task Callback Delay Mechanism

```python
import time

def task_callback(output):
    print("\n⏳ Rate limit için 60 saniye bekleniyor...\n")
    time.sleep(60)  # Wait 60 seconds after each task
```

#### 3. Crew-Level Rate Limiting

```python
Crew(
    agents=self.agents,
    tasks=self.tasks,
    max_rpm=10,                    # Max 10 requests per minute
    cache=True,                    # Cache repeated queries
    task_callback=task_callback,   # Execute delay after each task
)
```

This **triple-layer protection** ensures stable execution without hitting rate limits:

```
┌─────────────────────────────────────────────────────────────┐
│  Layer 1: LiteLLM Auto-Retry (5 attempts, 15s intervals)    │
├─────────────────────────────────────────────────────────────┤
│  Layer 2: Task Callback (60s delay between tasks)           │
├─────────────────────────────────────────────────────────────┤
│  Layer 3: Crew max_rpm (10 requests/minute throttle)        │
└─────────────────────────────────────────────────────────────┘
```

---

## 📊 Example Output: Castles in Germany

### 🔍 Trend Analysis Results

#### Top 10 High-Velocity Hashtags

| Rank | Hashtag | Category |
|------|---------|----------|
| 1 | #NeuschwansteinCastle | Landmark |
| 2 | #CastlesOfGermany | Niche |
| 3 | #FairytaleCastles | Aesthetic |
| 4 | #GermanCastles | Geographic |
| 5 | #BavariaTourism | Tourism |
| 6 | #MedievalArchitecture | Architecture |
| 7 | #FairyTaleLandmarks | Aesthetic |
| 8 | #TravelGermany | Travel |
| 9 | #HistoricCastles | Heritage |
| 10 | #GermanHeritage | Cultural |

#### Viral Content Patterns

1. **Fairytale Castle Inspiration** — Disney connection hooks
2. **Fairy-Tale Masterpiece** — Bavarian Alps imagery
3. **Royal Legacy** — Historical storytelling

---

### 📅 5-Day Content Calendar

| Day | Theme | Hook | Strategy |
|-----|-------|------|----------|
| **Monday** | Awareness | "Step into a Fairytale" | Neuschwanstein + Disney inspiration |
| **Tuesday** | Engagement | "Guess the Castle" | Interactive quiz content |
| **Wednesday** | Conversion | "Plan Your Dream Getaway" | Travel guide + booking CTA |
| **Thursday** | Engagement | "Royal Legacy" | Heidelberg Castle history |
| **Friday** | Conversion | "Experience the Magic" | Promo + castle hotel booking |

---

### 🎨 Visual Prompt Example

**Monday: "Step into a Fairytale"**

```
Subject: Iconic Neuschwanstein Castle in Bavaria, Germany, 
         with snow-capped Alps in the background.

Environment: Majestic Bavarian Alps with a misty morning atmosphere.

Lighting: Warm golden light with soft pink hues, 
          simulating a fairy-tale atmosphere.

Mood: Whimsical, magical, and inviting.

Style: Wide-angle shot from a low vantage point, 
       emphasizing the castle's grandeur.
```

---

### ✍️ Caption Example

**Monday Post:**

> Step into a fairytale and discover the enchanting world of Germany's castles. Get ready to be mesmerized by the grandeur of Neuschwanstein Castle, the iconic fairytale castle that inspired Disney's magic. ✨🏰
>
> **💬 CTA:** Comment below with your favorite fairytale castle!
>
> **#️⃣ Hashtags:** #NeuschwansteinCastle #FairytaleCastles #GermanCastles #BavariaTourism #TravelGermany

---

## 📁 Project Structure

```
instagram-crew/
├── 📄 main.py                 # Entry point
├── 📄 crew.py                 # Agent & Crew definitions
├── 📁 config/
│   ├── 📄 agents.yaml         # Agent configurations
│   └── 📄 tasks.yaml          # Task definitions
├── 📁 tools/
│   └── 📄 search.py           # Custom Serper integration
├── 📄 .env                    # API keys (not tracked)
├── 📄 market_research.md      # Output: Trend report
├── 📄 final-content-strategy.md  # Output: Full strategy
└── 📄 README.md               # This file
```

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- [CrewAI](https://github.com/joaomdmoura/crewAI) — Multi-agent orchestration framework
- [Groq](https://groq.com) — Ultra-fast LLM inference
- [Serper.dev](https://serper.dev) — Google Search API
- [LangChain](https://langchain.com) — LLM application framework

---

<p align="center">
  <strong>Built with 🤖 AI Agents & ❤️ by the Instagram Crew Team</strong>
</p>

<p align="center">
  <a href="#-instagram-crew">⬆️ Back to Top</a>
</p>
