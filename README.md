# Security Remediation Agent

A GitLab Duo AI agent that automatically detects and fixes 
security vulnerabilities in your codebase.

## How It Works

1. **Detects** — Bandit SAST scanner finds vulnerabilities on every push
2. **Analyzes** — AI agent reasons about each vulnerability
3. **Fixes** — Generates patched code + plain English explanation
4. **Ships** — Automatically opens a Merge Request with the fix

## Demo

Given this vulnerable code:
```python
# shell injection risk
subprocess.call(user_input, shell=True)
```

The agent automatically opens an MR with:
- Plain English explanation of the risk
- Fixed code using `shlex.split`
- A pytest test case verifying the fix

## Setup
```bash
git clone https://gitlab.com/debarpita.ddash-group/security-remediation-agent
cd security-remediation-agent
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Add to `.env`:
```
GROQ_API_KEY=your-key
GITLAB_TOKEN=your-token
GITLAB_PROJECT_ID=your-project-id
```

Run:
```bash
bandit -r . -f json -o sast-report.json
python agent/remediator.py
```

## Architecture
```
Code Push → Bandit SAST → sast-report.json
                               ↓
                        analyzer.py
                        (prioritize by severity)
                               ↓
                        remediator.py
                        (AI generates fix)
                               ↓
                        gitlab_client.py
                        (opens real MR)
```

## Tech Stack
- **AI:** Groq (llama-3.3-70b) → swappable with GitLab Duo / Nova
- **Scanner:** Bandit SAST
- **GitLab API:** python-gitlab
- **Pipeline:** GitLab CI/CD

## Vulnerabilities Detected
- Shell injection (subprocess)
- Unsafe deserialization (pickle)
- Weak cryptography (MD5)
- And more via Bandit rules# Security Remediation Agent
# Security Remediation Agent
