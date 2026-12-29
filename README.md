Farmguide-AI

An AI-Powered Agricultural Assistance System

1. Project Overview

Farmguide-AI is an AI-powered agricultural assistance application designed to provide farmers with accessible information and guidance on farming activities.

The project uses an open-source language model to assist users with agricultural questions, crop and fertilizer recommendations, and planting calendar information.

The application is being developed using Python and Gradio, with MiniCPM5-2B as the selected language model.

The current application is scoped to Kano State and the six crops covered by the local crop guide: Maize, Rice, Sorghum, Millet, Cowpea, and Groundnut.

2. Project Objectives

The main objectives of Farmguide-AI are to:

- Provide accessible answers to common agricultural questions.
- Assist farmers with crop and fertilizer recommendations.
- Provide useful information about planting and harvesting periods.
- Make agricultural information easier to understand and access.
- Demonstrate the practical application of open-source language models in agriculture.

3. Main Use Cases

The application is organized around three main use cases.

3.1 Farming Q&A Assistant

Allows users to ask agricultural questions and receive relevant information and explanations.

3.2 Crop and Fertilizer Recommendation

Provides crop-related guidance and fertilizer recommendations based on available agricultural information and relevant user inputs.

3.3 Planting Calendar

Provides information about suitable planting and harvesting periods based on available agricultural data.

Note: When the local crop guide has matching information, answers are based on it and include the source. For general conversation and questions outside the guide, the application replies using the language model. It should not invent specific fertilizer doses, pesticide mixing instructions, or planting dates for a particular location; users should verify important recommendations with a local agricultural extension officer.

4. Technology Stack

Component| Technology
Programming Language| Python
User Interface| Gradio
AI Language Model| MiniCPM5-2B
Model Format| GGUF (Q4_K_M)
Model Inference Engine| llama.cpp
Model Communication| Python HTTP connector
Testing Framework| Pytest
Version Control| Git and GitHub
Automation / CI| GitHub Actions

The current AI/ML implementation uses llama.cpp to run the MiniCPM5-2B GGUF model locally. A Python connector communicates with the model server and receives generated responses.

5. AI Model Information

Selected Model: MiniCPM5-2B

Model Repository:

https://huggingface.co/openbmb/MiniCPM5-2B-GGUF

Selected Model File: "MiniCPM5-2B-Q4_K_M.gguf"

The model is run locally using llama.cpp. A Python connector sends agricultural questions to the model server and receives generated responses.

The Gradio interface allows users to interact with the model through a browser.

The current AI/ML implementation supports general agricultural question answering. Crop recommendations, fertilizer recommendations and planting calendar features require further development and verified agricultural data.

For additional implementation details, setup instructions and known limitations, see:

"docs/AI_ML_INTEGRATION.md"

Licensing: The repository is licensed under Apache License 2.0. External models, datasets and other third-party resources retain their respective licences and usage conditions.

6. Project Repository Structure

The repository is organized into the following main directories and files:

Farmguide-AI/
│
├── .github/
│   └── workflows/
│       └── ci.yml
│
├── data/
│   └── Agricultural datasets and structured farming information
│
├── docs/
│   └── Project documentation and integration guides
│
├── src/
│   └── Application source code
│
├── tests/
│   └── Automated and functional tests
│
├── .gitignore
├── CONTRIBUTING.md
├── LICENSE
├── README.md
├── app.py
├── pytest.ini
└── requirements.txt

Main Directories and Files

- ".github/workflows/": Contains GitHub Actions workflows for automated checks and continuous integration.
- "data/": Stores agricultural datasets and structured farming information.
- "docs/": Contains project documentation, implementation guides and supporting materials.
- "src/": Contains the application's source code, including model integration and backend components.
- "tests/": Contains automated and functional tests.
- "app.py": Application entry point.
- "pytest.ini": Pytest configuration.
- "requirements.txt": Python project dependencies.
- "CONTRIBUTING.md": Guidelines for contributing to the project.
- "LICENSE": Apache License 2.0.
- ".gitignore": Specifies files and directories Git should ignore.

The repository structure may be expanded as additional application features and components are integrated.

7. Project Team

The project is organized into five subteams.

7.1 Product & Project Management

Full Name| Registration Number| GitHub Username| Assigned Role
Abdullahi Haruna Abdullahi| 00819| @yaawaleed-tech| Project Manager, Subteam Lead
Hussaini Halliru Abdulrahman| 00818| @HussainHalliru| Product Owner
Hauwa Kuliya Maliki| 00858| @Hauwamk| Product Analyst

7.2 AI/ML Engineering

Full Name| Registration Number| GitHub Username| Assigned Role
Yusuf Hudu| 00859| @yusufhudu2001fta-debug| Subteam Lead, AI/ML Engineer
Alhassan Sagir Uba| 00808| Pending| AI/ML Engineer

7.3 Backend & API

Full Name| Registration Number| GitHub Username| Assigned Role
Ahmad Farouk Umar| 00848| @Ahmadfarouk01| Subteam Lead, Backend Engineer
Mus'ab Umar| 00849| @engmusabumar| Backend Engineer

7.4 Frontend

Full Name| Registration Number| GitHub Username| Assigned Role
Abdulrahman Muhammad| 00838| @Amerhn| Subteam Lead, Frontend Engineer
Hamisu Iliyasu Alhaji| 00829| @Hamisu01| Frontend Engineer

7.5 QA, Testing & DevOps

Full Name| Registration Number| GitHub Username| Assigned Role
Ahmad Dauda Idris| 00828| @AhmadID828| Subteam Lead, QA Engineer / Code Reviewer
Usman Aminu Muhammad| 00839| @UsmanA3| Repository Manager, QA Engineer / Code Reviewer

8. Installation and Setup

Prerequisites

- Windows computer.
- Python 3.11 or a compatible version supported by the project dependencies.
- Git.
- llama.cpp.
- MiniCPM5-2B GGUF model file.

Step 1: Clone the Repository

git clone https://github.com/UsmanA3/Farmguide-AI.git
cd Farmguide-AI

Step 2: Create a Python Virtual Environment

py -3.11 -m venv .venv

Activate the environment:

.venv\Scripts\activate

Step 3: Install Python Dependencies

python -m pip install --upgrade pip
pip install -r requirements.txt

Step 4: Install llama.cpp

Install llama.cpp using an appropriate installation method for your operating system.

For Windows, the following command may be used where WinGet support is available:

winget install llama.cpp

Confirm installation:

llama-cli --version

Step 5: Download the Model

Download "MiniCPM5-2B-Q4_K_M.gguf" from:

https://huggingface.co/openbmb/MiniCPM5-2B-GGUF

Keep the model file outside the project repository.

Step 6: Start the Model Server

Start the llama.cpp server, replacing the model path with the actual location of your downloaded model:

llama-server -m "C:\Farmguide-Models\MiniCPM5-2B-Q4_K_M.gguf" -c 2048 -t 4 --host 127.0.0.1 --port 8080

Step 7: Start the Gradio Application

Open another terminal window in the project directory and activate the virtual environment.

Run:

python app.py

This starts the tabbed interface with the Ask, Crop & Fertilizer, and Planting Calendar tabs (scoped to Kano State).

Open the application in your browser:

http://127.0.0.1:7860

To use port 7861 instead, set GRADIO_SERVER_PORT=7861 before running python app.py.

Note: "python -m src.gradio_app" starts an older chat-only interface without the tabs.

For additional implementation and testing details, see "docs/AI_ML_INTEGRATION.md".

9. Contribution Guidelines

Contributions are managed through GitHub to ensure that development work is organized, traceable and properly reviewed.

All contributors are expected to:

1. Work on their assigned tasks.
2. Create or use an appropriate GitHub Issue to track their work.
3. Make changes through a separate feature branch or fork.
4. Use meaningful commit messages.
5. Submit a Pull Request (PR) for review.
6. Address review comments where necessary.
7. Provide relevant test evidence for submitted changes.
8. Follow the repository's branch protection and review requirements.

Branch Naming Examples

feature/farming-assistant
feature/crop-recommendation
feature/planting-calendar
feature/guide-retrieval
fix/input-validation
test/application-tests
docs/update-readme

Commit Message Examples

feat: add farming assistant interface
fix: handle empty user input
test: add crop recommendation tests
docs: update project documentation
ci: update GitHub Actions workflow

Pull Request and Review Policy

- All code changes must be submitted through Pull Requests.
- Feature Pull Requests must target the "dev" branch.
- Pull Requests must be reviewed by designated QA reviewers.
- Contributors must address requested changes before approval.
- Required automated checks must pass before merging.
- Contributors must not bypass the review process.
- Direct pushes to protected branches are not permitted.
- Only the course tutor is authorized to merge Pull Requests into "main".
- Changes intended for "main" must follow the project's approved release and review process.

10. Testing and Continuous Integration

The project uses Pytest for automated testing.

The "tests/" directory contains automated and functional tests for the application's components.

Run the tests locally using:

python -m pytest -v

GitHub Actions is used for Continuous Integration (CI) to automate relevant checks, including:

- Python syntax validation.
- Automated tests.
- Additional code quality checks as they are integrated.
- Basic application checks that do not require downloading the full AI model.

The CI workflow is maintained in:

".github/workflows/ci.yml"

The workflow is configured to run on pushes and Pull Requests targeting the "dev" and "main" branches.

11. Project Documentation

Additional project documents and supporting materials are maintained in the "docs/" directory.

These may include:

- Project work plan and task assignments.
- Product definition and functional scope.
- Use cases and requirements.
- Acceptance criteria.
- Agricultural data sources.
- Testing documentation.
- Application architecture and implementation notes.
- AI/ML integration documentation.

12. License

This project is licensed under the Apache License 2.0.

See the "LICENSE" file for details.

Important: External AI models, datasets and other third-party resources retain their respective licences and usage conditions. These should be documented separately where applicable.

---

Project: Farmguide-AI
Course: SWE4206
Project Type: Open-Source AI Application Development
Programming Language: Python
Repository License: Apache License 2.0
