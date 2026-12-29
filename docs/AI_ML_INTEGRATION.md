
# Farmguide-AI: AI/ML Integration Documentation

## 1. Overview

This document describes the integration of MiniCPM5-2B into Farmguide-AI.

The implementation provides a local agricultural question-and-answer assistant using:

- MiniCPM5-2B as the language model.
- GGUF quantization for local model inference.
- llama.cpp as the model inference server.
- Python as the integration language.
- Gradio as the chat interface.

## 2. Selected Model

**Model:** MiniCPM5-2B

**Model developer:** OpenBMB

**Official GGUF repository:**
https://huggingface.co/openbmb/MiniCPM5-2B-GGUF

**Selected file:** MiniCPM5-2B-Q4_K_M.gguf

**Format:** GGUF

**Quantization:** Q4_K_M

**Model licence:** Apache License 2.0 (Apache-2.0).

The official OpenBMB repository identifies Apache-2.0 as the applicable licence for the model and its weights.

The selected quantized model is approximately 1.56 GB and makes local inference more practical on computers with limited resources.

The model licence is separate from the Farmguide-AI project's own licence. Users must comply with the model's licence conditions.

## 3. Development Environment

- Operating system: Windows
- Programming language: Python 3.14
- Model server: llama.cpp
- User interface: Gradio 6.34.0
- Communication: Local HTTP API
- Version control: Git and GitHub

## 4. System Architecture

### 4.1 Language Model

MiniCPM5-2B receives agricultural questions and generates responses. llama.cpp loads and runs the GGUF model.

### 4.2 Python Model Connector

File: `src/model_connector.py`

The connector:

- Accepts questions from the application.
- Validates user input.
- Sends requests to the local model server.
- Receives and validates model responses.
- Handles invalid JSON and missing response fields.
- Handles HTTP errors and connection failures.
- Returns generated answers to the application.

### 4.3 Gradio Interface

File: `src/gradio_app.py`

The Gradio interface provides a browser-based chat experience where users can submit agricultural questions and view responses.

Technical error details are not displayed directly to users.

Local address: `http://127.0.0.1:7861`

## 5. Request Flow

1. A user enters an agricultural question in the Gradio interface.
2. Gradio calls the Python response function.
3. The Python connector sends the question to the llama.cpp server.
4. MiniCPM5-2B processes the question.
5. The model server returns the generated response.
6. The connector validates the response.
7. Gradio displays the response to the user.

The model server API endpoint is:

`http://127.0.0.1:8080/v1/chat/completions`

## 6. Installation and Configuration

### Prerequisites

- Windows computer.
- Python 3.14 or a compatible Python version.
- Git.
- llama.cpp.
- MiniCPM5-2B GGUF model file.

### Step 1: Install llama.cpp

```powershell
winget install llama.cpp
```

Confirm installation:

```powershell
llama-cli --version
```

### Step 2: Download the model

Download `MiniCPM5-2B-Q4_K_M.gguf` from the official repository:

https://huggingface.co/openbmb/MiniCPM5-2B-GGUF

Example location:

`C:\Farmguide-Models\MiniCPM5-2B-Q4_K_M.gguf`

Keep the model outside the Git repository.

### Step 3: Create a Python environment

```powershell
py -3.14 -m venv .venv
```

Install Gradio:

```powershell
.\.venv\Scripts\python.exe -m pip install gradio
```

### Step 4: Start the model server

```powershell
llama-server -m "C:\Farmguide-Models\MiniCPM5-2B-Q4_K_M.gguf" -c 2048 -t 4 --host 127.0.0.1 --port 8080
```

Keep this terminal open.

### Step 5: Start the Gradio application

Open another PowerShell window in the project directory:

```powershell
.\.venv\Scripts\python.exe -m src.gradio_app
```

Open:

`http://127.0.0.1:7861`

## 7. Testing

Automated tests are located in:

`tests/test_model_connector.py`

Run them using:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

The following automated tests passed:

| Test | Result |
|---|---|
| Empty question validation | Passed |
| Spaces-only question validation | Passed |
| Non-string question validation | Passed |
| Successful model response using a mock | Passed |
| Invalid JSON response handling | Passed |
| Missing choices field handling | Passed |
| Empty choices handling | Passed |
| Missing message field handling | Passed |
| Empty model answer handling | Passed |
| HTTP error handling | Passed |
| Connection error handling | Passed |

**Total: 11 automated tests passed.**

The automated response tests use mocked HTTP responses. They do not load the actual AI model.

## 8. Model Evaluation and Observations

Initial manual experiments showed that MiniCPM5-2B can generate readable answers to general agricultural questions.

However, some experiments produced inaccurate or unsupported agricultural recommendations.

The model should therefore not be treated as an authoritative agricultural information source.

## 9. Limitations

- No verified Nigerian agricultural knowledge base is connected yet.
- Retrieval-Augmented Generation (RAG) is not implemented.
- Agricultural recommendations may contain inaccurate information.
- The local model server must be running before users can communicate with the assistant.
- Performance depends on the computer's hardware.
- Crop, fertilizer, and planting recommendations require verification.

## 10. Future Improvements

1. Integrating verified Nigerian agricultural datasets.
2. Implementing Retrieval-Augmented Generation (RAG).
3. Improving agricultural response evaluation.
4. Adding crop recommendation and planting calendar modules.
5. Improving input validation and error handling.
6. Integrating the model connector with the main application and backend API.

## 11. Deployment Note

The current implementation is a local development setup.

The model server and Gradio interface bind to localhost. The application is not configured for public production deployment.

Model weights must remain outside the Git repository.

The model's licence and usage conditions must be respected independently of the Farmguide-AI project licence.

---

**Project:** Farmguide-AI

**Component:** AI/ML Engineering

**Selected Model:** MiniCPM5-2B

**Model Licence:** Apache-2.0

**GGUF Source:** OpenBMB, Hugging Face

**Inference Engine:** llama.cpp

**Interface:** Gradio
