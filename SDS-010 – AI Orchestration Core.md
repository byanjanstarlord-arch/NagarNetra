# NagarNetra

# Software Design Specification

# SDS-010 – AI Orchestration Core

---

## Document Information

**Document ID:** NN-SDS-010

**Version:** 1.0

**Status:** Approved

**Module:** AI Orchestration Core

Dependencies

* SDS-001
* SDS-002
* SDS-005
* SDS-007

---

# 1. Django App

```text
ai_core
```

---

# 2. Folder Structure

```text
ai_core/

providers/

services/

prompts/

validators/

cache/

logs/

utils/
```

---

# 3. Provider Files

```text
base_provider.py

gemini_provider.py

openrouter_provider.py

groq_provider.py
```

---

# 4. Core Files

```text
manager.py

router.py

health_monitor.py

provider_registry.py

response_validator.py

provider_selector.py

prompt_manager.py

cache_manager.py

logger.py

exceptions.py

constants.py
```

---

# 5. AI Providers

Gemini

OpenRouter

Groq

Provider Priority

Configurable

---

# 6. Supported Tasks

Image Analysis

Issue Classification

Issue Summary

Priority Detection

Severity Detection

Department Recommendation

Duplicate Detection

Citizen Chat

Authority Assistant

---

# 7. AI Workflow

Receive Request

↓

Validate Input

↓

Identify Task

↓

Select Provider

↓

Generate Prompt

↓

Call Provider

↓

Validate Response

↓

Return Structured JSON

↓

Log Request

---

# 8. Provider Selection

Check API Key

↓

Check Health

↓

Check Rate Limit

↓

Check Capability

↓

Select Best Provider

---

# 9. Automatic Failover

Provider Fails

↓

Log Error

↓

Select Next Provider

↓

Retry

↓

Return Result

Maximum Retry

3

---

# 10. No Hardcoded Responses

Never

Return fake AI output

Never

Generate fallback text manually

If all providers fail

Return

```text
AI service is temporarily unavailable.
Please try again later.
```

---

# 11. Prompt Manager

Store prompts separately

```text
prompts/

issue_analysis.txt

citizen_chat.txt

authority_chat.txt

duplicate_detection.txt

priority_detection.txt
```

---

# 12. Response Format

Every provider returns

Standard JSON

Fields

Provider

Model

Summary

Category

Priority

Severity

Department

Confidence

Recommendations

Raw Response

Latency

Timestamp

---

# 13. Response Validation

Required Fields

Summary

Category

Priority

Severity

Department

Confidence

If Invalid

Retry

If Still Invalid

Switch Provider

---

# 14. Health Monitor

Track

Provider Status

Latency

Success Rate

Failure Count

Average Response Time

Last Success

Last Failure

---

# 15. Logging

Store

Request ID

Provider

Model

Task

Latency

Status

Error

Timestamp

---

# 16. Cache

Cache AI Responses

Configurable TTL

Cache Key

Task

Image Hash

Prompt Hash

Provider

---

# 17. Services

```text
ai_core/services/

analysis_service.py

chat_service.py

provider_service.py

health_service.py
```

---

# 18. Manager Responsibilities

Receive Request

Select Task

Call Router

Validate Response

Return Result

Log Everything

---

# 19. Router Responsibilities

Task Detection

Provider Selection

Retry Logic

Provider Switching

---

# 20. Provider Interface

Each Provider Must Implement

initialize()

health_check()

analyze()

chat()

validate()

---

# 21. Validation Rules

API Key Exists

Image Exists

Prompt Exists

Response JSON Valid

Confidence Present

---

# 22. Rate Limiting

Track

Daily Requests

Hourly Requests

Failures

429 Responses

---

# 23. AI Dashboard Data

Provider

Status

Latency

Requests

Failures

Success Rate

Last Used

---

# 24. Database Models

AIProvider

AIRequest

AIResponse

AIHealth

AIUsage

---

# 25. Error Handling

Timeout

↓

Retry

429

↓

Switch Provider

500

↓

Retry

Invalid JSON

↓

Validate

↓

Retry

↓

Switch Provider

No Provider Available

↓

Return Error

---

# 26. Security

API Keys

Environment Variables Only

No Hardcoded Keys

No Client Exposure

Server Side Calls Only

---

# 27. Performance

Parallel Health Checks

Connection Reuse

Timeout

30 Seconds

Maximum Retry

3

Async Ready Architecture

---

# 28. Notifications

Provider Down

↓

Log

↓

Admin Notification

Provider Restored

↓

Update Health

---

# 29. Deliverables

AI Manager

Provider Registry

Provider Router

Prompt Manager

Health Monitor

Response Validator

Logging

Caching

Provider Switching

---

# 30. Acceptance Criteria

✓ Gemini Supported

✓ OpenRouter Supported

✓ Groq Supported

✓ Automatic Failover Works

✓ Response Validation Works

✓ Health Monitoring Works

✓ Logging Works

✓ No Hardcoded AI Responses

✓ API Keys Protected

✓ Structured JSON Returned

---

## Future Scope

Provider Performance Ranking

Cost-Based Provider Selection

Streaming Responses

Vision + Voice Models

Model Benchmarking

Automatic Prompt Optimization

Custom Local Models

---

**End of Document**

**Next**

**SDS-011 – Notifications & Real-Time Updates**
