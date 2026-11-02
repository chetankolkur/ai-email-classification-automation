# AI Email Classification and Customer Support Automation System

An AI-powered email classification prototype that reads emails from Microsoft Outlook using the Microsoft Graph API and classifies them with a Large Language Model (LLM) through the Groq API.

The goal is to help customer-support teams identify support requests, complaints, general inquiries, and junk/spam more efficiently. The planned production workflow includes AWS processing, Zoho Desk ticket creation, and human approval of AI-generated reply drafts.

## Current Features

- Connects to Microsoft Outlook through the Microsoft Graph API.
- Retrieves email messages and their metadata.
- Uses a Groq-hosted LLM to classify email content.
- Identifies an email category, priority, intent, and reason.
- Monitors for newly received messages in the local polling prototype.
- Tracks processed message IDs locally to reduce duplicate processing.
- Keeps API credentials and access tokens in environment variables.

## Email Categories

The prototype is designed to classify messages into categories such as:

- Customer Support
- Complaint
- General Inquiry
- Junk/Spam
- Other

It also estimates priority (for example, Low, Medium, or High) and summarizes the email's intent.

## Technology Stack

- **Python** — application logic
- **Microsoft Graph API** — access to Outlook messages
- **Groq API** — LLM inference for email classification
- **Groq Python SDK** — Python client for calling the Groq API
- **python-dotenv** — loading local environment variables
- **Requests** — making HTTP requests where needed
- **Git and GitHub** — version control and source-code hosting

## Architecture

### Current local prototype

```text
Microsoft Outlook
       |
       v
Microsoft Graph API
       |
       v
Python email reader / polling script
       |
       v
Groq API (LLM classification)
       |
       v
Category + Priority + Intent + Reason
       |
       v
Terminal output / local processing record
```

### Planned production architecture

```text
Microsoft Outlook
       |
       v
Microsoft Graph API
       |
       v
Amazon API Gateway
       |
       v
AWS Lambda (Ingestion)
       |
       v
Amazon SQS
       |
       v
AWS Lambda (Classification Worker)
       |
       v
Groq API (LLM inference)
       |
       +--------------------+
       |                    |
       v                    v
Support / Complaint      Other categories
       |
       v
Zoho Desk API (planned ticket integration)
       |
       v
Amazon DynamoDB (planned status tracking)
       |
       v
Human review and approval before sending any AI-drafted reply
```

**Implementation status:** The local Outlook-to-Groq classification prototype is implemented. AWS services, Zoho Desk integration, DynamoDB persistence, and the human-approval workflow are planned components and should not be considered implemented until they have been built and tested.

## Project Files

- `main.py` — basic Groq email-classification example using sample emails.
- `outlook_reader.py` — Outlook/Graph API setup and reader-related code.
- `test_outlook.py` — test script for retrieving messages from Microsoft Graph.
- `outlook_groq_demo.py` — demonstration of retrieving an Outlook email and classifying it with Groq.
- `auto_outlook_classifier.py` — local polling prototype that detects new messages and classifies them.
- `.env` — local secrets and configuration; **must not be committed to GitHub**.
- `processed_email_ids.json` — local record of processed message IDs; generated at runtime and excluded from Git.
- `classification_results.csv` — local classification output, if generated; excluded from Git.
- `.gitignore` — excludes secrets and local/generated files.

## Prerequisites

- Python 3.12 or a compatible Python version.
- A Microsoft account/mailbox that can access the required Microsoft Graph endpoints.
- A Microsoft Graph access token with the appropriate mail-reading permissions.
- A Groq API key.
- Git (optional, for version control).

## Setup on Windows

### 1. Clone the repository

```powershell
git clone https://github.com/chetankolkur/ai-email-classification-automation.git
cd ai-email-classification-automation
```

### 2. Create and activate a virtual environment

Using Python:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If you use Anaconda, activate your existing environment instead:

```powershell
conda activate aiml
```

### 3. Install dependencies

Install the packages used by the scripts:

```powershell
python -m pip install groq python-dotenv requests msal
```

If you add or change imports in the project, update the dependency list accordingly. A `requirements.txt` file can be added to make dependency installation reproducible.

### 4. Configure environment variables

Create a local file named `.env` in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here   "SECRET TOKENS Cannot be disclosed !!"
GRAPH_ACCESS_TOKEN=your_graph_access_token_here
```

Replace the example values with your own credentials. Do not commit `.env`, share access tokens, or put secrets in source code, screenshots, README files, or public issue reports.

A Graph access token is temporary and expires. Obtain a fresh token using an approved Microsoft Graph authentication flow when needed. The required permissions depend on how authentication is configured.

### 5. Run the classifier

Run the basic sample-email classifier:

```powershell
python main.py
```

Run the Outlook-to-Groq demonstration:

```powershell
python outlook_groq_demo.py
```

Run the local Outlook polling prototype:

```powershell
python auto_outlook_classifier.py
```

The polling script requires a valid Graph access token and a working Groq API key. Stop a running polling script with `Ctrl+C`.

## Security and Privacy

- Never commit `.env`, API keys, access tokens, passwords, or other credentials.
- Do not commit real customer emails or other confidential company data.
- Keep the GitHub repository private unless your mentor or company authorizes public sharing.
- Use the minimum required Microsoft Graph permissions.
- Review classifications and AI-generated reply drafts before taking customer-facing action.
- The current prototype classifies messages; it should not automatically send replies without a reviewed and tested approval workflow.

## Limitations

- The local prototype relies on an access token that may expire.
- Polling is a simple prototype approach; a production integration may use Microsoft Graph change notifications or another approved event-driven design.
- LLM classifications can be incorrect. They should be validated and monitored.
- AWS deployment, Zoho Desk ticket creation, DynamoDB tracking, and human approval are not yet implemented in the local prototype.

## Future Improvements

- Implement secure, renewable Microsoft Graph authentication.
- Add input validation, structured logging, retries, and error handling.
- Add automated tests and a dependency lock/list.
- Integrate AWS API Gateway, Lambda, and SQS.
- Create Zoho Desk tickets for eligible support emails.
- Store processing status and ticket identifiers in DynamoDB.
- Add a human-review workflow for AI-generated reply drafts.
- Add evaluation metrics to measure classification quality.

## Learning Goals

This project is being developed to learn and apply:

- REST APIs and authentication
- Python application development
- Large Language Models and prompt engineering
- Email classification and priority detection
- Event-driven cloud architecture
- Secure integration with customer-support systems

## Author

**Chetan Kolkur**

GitHub: [@chetankolkur](https://github.com/chetankolkur)
