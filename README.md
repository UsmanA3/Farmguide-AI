# Farmguide-AI

## An AI-Powered Agricultural Assistance System

## 1. Project Overview

Farmguide-AI is an AI-powered agricultural assistance application designed to provide farmers with accessible information and guidance on farming activities.

The project uses a lightweight language model to assist users with agricultural questions, crop and fertilizer recommendations, and planting calendar information.

The application is being developed using Python and Gradio, with MiniCPM5-2B as the selected language model.

## 2. Project Objectives

The main objectives of Farmguide-AI are to:

- Provide accessible answers to common agricultural questions.
- Assist farmers with crop and fertilizer recommendations.
- Provide useful information about planting and harvesting periods.
- Make agricultural information easier to understand and access.
- Demonstrate the practical application of open-source language models in agriculture.

## 3. Main Use Cases

The application is organized around three main use cases:

### 3.1 Farming Q&A Assistant

Allows users to ask agricultural questions and receive relevant information and explanations.

### 3.2 Crop and Fertilizer Recommendation

Provides crop-related guidance and fertilizer recommendations based on available agricultural information and relevant user inputs.

### 3.3 Planting Calendar

Provides information about suitable planting and harvesting periods based on available agricultural data.

**Note:** Recommendations and answers will be based on the agricultural information available to the system. The application should communicate when information is unavailable rather than inventing unsupported recommendations.

## 4. Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| User Interface | Gradio |
| AI Language Model | MiniCPM5-2B |
| Model Format | GGUF (Q4_K_M) |
| Model Inference Engine | llama.cpp |
| Model Communication | Python HTTP connector |
| Testing | Python unittest |
| Version Control | Git and GitHub |
| Automation / CI | GitHub Actions |

The current AI/ML implementation uses llama.cpp to run the MiniCPM5-2B GGUF model locally. Other dependencies may support additional project components as development continues.

## 5. AI Model Information

**Selected Model:** MiniCPM5-2B

**Model Repository:**

https://huggingface.co/openbmb/MiniCPM5-2B-GGUF

**Selected Model File:** MiniCPM5-2B-Q4_K_M.gguf

The model is run locally using llama.cpp. A Python connector sends agricultural questions to the model server and receives generated responses.

The Gradio interface allows users to interact with the model through a browser.

The current implementation supports general agricultural question answering. Crop recommendations and planting calendar features require further development and verified agricultural data.

For implementation details, installation instructions, testing results, and limitations, see:

`docs/AI_ML_INTEGRATION.md`

## 6. Project Repository Structure

```text
Farmguide-AI/
│
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── requirements.txt
├── .gitignore
│
├── app.py
│
├── data/
│   └── Agricultural datasets and structured farming information
│
├── src/
│   └── Application source code
│
├── tests/
│   └── Automated and functional tests
│
├── docs/
│   └── Project documentation
│
└── .github/
    └── workflows/
        └── ci.yml
```

The repository structure may be expanded or adjusted as the development teams agree on the final application architecture.

## 7. Project Team

The project is organized into five subteams.

### 7.1 Product & Project Management

| Full Name | Registration Number | GitHub Username | Assigned Role |
|---|---|---|---|
| Abdullahi Haruna Abdullahi | 00819 | [@yaawaleed-tech](https://github.com/yaawaleed-tech) | Project Manager, Subteam Lead |
| Hussaini Halliru Abdulrahman | 00818 | [@HussainHalliru](https://github.com/HussainHalliru) | Product Owner |
| Hauwa Kuliya Maliki | 00858 | [@Hauwamk](https://github.com/Hauwamk) | Product Analyst |

### 7.2 AI/ML Engineering

| Full Name | Registration Number | GitHub Username | Assigned Role |
|---|---|---|---|
| Yusuf Hudu | 00859 | [@yusufhudu2001fta-debug](https://github.com/yusufhudu2001fta-debug) | Subteam Lead, AI/ML Engineer |
| Alhassan Sagir Uba | 00808 | Pending | AI/ML Engineer |

### 7.3 Backend & API

| Full Name | Registration Number | GitHub Username | Assigned Role |
|---|---|---|---|
| Ahmad Farouk Umar | 00848 | [@Ahmadfarouk01](https://github.com/Ahmadfarouk01) | Subteam Lead, Backend Engineer |
| Mus'ab Umar | 00849 | [@engmusabumar](https://github.com/engmusabumar) | Backend Engineer |

### 7.4 Frontend

| Full Name | Registration Number | GitHub Username | Assigned Role |
|---|---|---|---|
| Abdulrahman Muhammad | 00838 | [@Amerhn](https://github.com/Amerhn) | Subteam Lead, Frontend Engineer |
| Hamisu Iliyasu Alhaji | 00829 | [@Hamisu01](https://github.com/Hamisu01) | Frontend Engineer |

### 7.5 QA, Testing & DevOps

| Full Name | Registration Number | GitHub Username | Assigned Role |
|---|---|---|---|
| Ahmad Dauda Idris | 00828 | [@AhmadID828](https://github.com/AhmadID828) | Subteam Lead, QA Engineer / Code Reviewer |
| Usman Aminu Muhammad | 00839 | [@UsmanA3](https://github.com/UsmanA3) | Repository Manager, QA Engineer / Code Reviewer |

## 8. Installation and Setup

### Prerequisites

- Windows computer.
- Python 3.14 or a compatible Python version.
- Git.
- llama.cpp.
- MiniCPM5-2B GGUF model file.

### Step 1: Clone the Repository

```powershell
git clone https://github.com/UsmanA3/Farmguide-AI
cd Farmguide-AI
```

### Step 2: Install llama.cpp

```powershell
winget install llama.cpp
```

Confirm installation:

```powershell
llama-cli --version
```

### Step 3: Download the Model

Download `MiniCPM5-2B-Q4_K_M.gguf` from:

https://huggingface.co/openbmb/MiniCPM5-2B-GGUF

Keep the model file outside the project repository.

### Step 4: Create a Python Environment

```powershell
py -3.14 -m venv .venv
```

Install Gradio:

```powershell
.\.venv\Scripts\python.exe -m pip install gradio
```

### Step 5: Start the Model Server

```powershell
llama-server -m "C:\Farmguide-Models\MiniCPM5-2B-Q4_K_M.gguf" -c 2048 -t 4 --host 127.0.0.1 --port 8080
```

### Step 6: Start the Gradio Application

Open another PowerShell window in the project directory:

```powershell
.\.venv\Scripts\python.exe -m src.gradio_app
```

Open the application in your browser:

http://127.0.0.1:7861

For additional implementation and testing details, see `docs/AI_ML_INTEGRATION.md`.

## 9. Contribution Guidelines

Contributions are managed through GitHub to ensure that development work is organized and traceable.

All contributors are expected to:

1. Work on their assigned tasks.
2. Create or use an appropriate GitHub Issue to track their work.
3. Make changes through a separate branch or fork.
4. Use meaningful commit messages.
5. Submit a Pull Request (PR) for review.
6. Address review comments where necessary.
7. Provide relevant test evidence for submitted changes.

### Branch Naming Examples

```text
feature/farming-assistant
feature/crop-recommendation
feature/planting-calendar
fix/input-validation
test/application-tests
docs/update-readme
```

### Commit Message Examples

```text
feat: add farming assistant interface
fix: handle empty user input
test: add crop recommendation tests
docs: update project documentation
```

### Pull Request and Review Policy

- All code changes must be submitted through Pull Requests.
- Feature Pull Requests must target the `dev` branch.
- Designated QA reviewers must review and approve Pull Requests before merging.
- Contributors must not bypass the review process.
## 10. Testing and Continuous Integration

The project includes a `tests/` directory for automated and functional testing.

GitHub Actions will be used for Continuous Integration (CI) to automate relevant checks, such as:

- Python syntax validation.
- Code quality checks.
- Automated tests.
- Basic application checks that do not require downloading the full AI model.

The CI workflow will be maintained in:

`.github/workflows/ci.yml`

## 11. Project Documentation

Additional project documents and supporting materials are maintained in the `docs/` directory.

These may include:

- Product definition and functional scope.
- Use cases and requirements.
- Acceptance criteria.
- Agricultural data sources.
- Testing documentation.
- Application architecture and implementation notes.

## 12. License

This project is licensed under the Apache License 2.0.

See the `LICENSE` file for details.

**Important:** External AI models, datasets, and other third-party resources retain their respective licenses and usage conditions. These should be documented separately where applicable.

---

**Project:** Farmguide-AI
**Course:** SWE4206
**Project Type:** Open-Source AI Application
**Development Language:** Python
**Repository License:** Apache License 2.0
