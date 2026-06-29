# NagarNetra

# AI System Architecture

---

# Objective

Provide a centralized AI orchestration layer that supports multiple AI providers with automatic failover, response validation, logging, caching, and future scalability.

The frontend and business logic must never communicate directly with any AI provider.

All AI operations pass through the AI Manager.

---

# Supported Providers

Primary

Gemini

Secondary

OpenRouter

Tertiary

Groq

Future

Claude

GPT

DeepSeek

Mistral

Llama

---

# Core Architecture

Citizen

↓

Django View

↓

Service Layer

↓

AI Manager

↓

Provider Selector

↓

Provider Adapter

↓

AI Provider

↓

Response Validator

↓

Database

↓

Frontend

---

# AI Manager

Central controller responsible for every AI operation.

Responsibilities

* Receive AI requests
* Build prompts
* Select provider
* Retry failed requests
* Switch providers automatically
* Validate responses
* Cache results
* Store logs
* Return standardized responses

---

# Provider Registry

Each provider contains

Provider Name

Enabled

Priority

Health Status

Model

Daily Usage

Daily Failures

Average Latency

API Key

---

# Provider Priority

Priority 1

Gemini

↓

Priority 2

OpenRouter

↓

Priority 3

Groq

Automatically continue to the next provider if the current provider fails.

---

# Provider Adapter Pattern

Every provider implements the same interface.

GeminiAdapter

OpenRouterAdapter

GroqAdapter

Future providers only require a new adapter without modifying existing code.

---

# AI Request Flow

Citizen Uploads Issue

↓

Validate Request

↓

Validate Image

↓

Compress Image

↓

Generate Prompt

↓

AI Manager

↓

Select Provider

↓

Call AI

↓

Receive Response

↓

Validate JSON

↓

Save Result

↓

Return Response

---

# Provider Failover

Gemini

↓

Failure

↓

Retry Once

↓

Failure

↓

OpenRouter

↓

Failure

↓

Retry Once

↓

Failure

↓

Groq

↓

Failure

↓

Return Error

Never generate fake responses.

Never return hardcoded responses.

---

# AI Response Validation

Every response must contain

Category

Summary

Severity

Priority

Department

Confidence

Recommended Action

If validation fails

Retry Current Provider

↓

Switch Provider

↓

Return Error

---

# JSON Validation

Accept only valid JSON.

Reject

Markdown

HTML

XML

Incomplete Objects

Invalid Keys

Unexpected Fields

---

# Prompt Manager

Store prompts centrally.

Supported Prompts

Issue Analysis

Duplicate Detection

Priority Detection

Severity Detection

Department Recommendation

Issue Summary

Citizen Assistant

Authority Assistant

Resolution Suggestion

Image Validation

---

# Image Processing

Validate File Type

Validate Size

Compress Image

Generate Hash

Store Temporary Copy

Send to AI

---

# Duplicate Detection

Generate Image Hash

↓

Search Existing Hashes

↓

Match Found

↓

Return Existing Analysis

↓

Otherwise Continue AI Analysis

---

# Cache Manager

Cache identical requests.

Cache Key

Image Hash

Description

Location

Category

Cache Duration

Configurable

---

# Health Monitor

Continuously track

Provider Status

Average Latency

Request Count

Success Rate

Failure Rate

Last Successful Request

Last Failure

---

# Retry Strategy

Timeout

↓

Retry Once

↓

Provider Switch

↓

Return Error

Maximum Retries Per Provider

1

---

# AI Logging

Store

Provider

Model

Prompt Name

Latency

Execution Time

Retry Count

Status

Timestamp

Issue ID

User ID

---

# AI Database Tables

AIProvider

AIHealth

AIRequest

AIResponse

AIUsage

AILog

PromptTemplate

---

# AI Response Format

```json
{
  "success": true,
  "provider": "Gemini",
  "model": "gemini-2.5-flash",
  "latency": 842,
  "data": {
    "category": "",
    "summary": "",
    "severity": "",
    "priority": "",
    "department": "",
    "confidence": 96,
    "recommended_action": ""
  }
}
```

---

# Failure Response

```json
{
  "success": false,
  "message": "AI service temporarily unavailable.",
  "provider": null,
  "data": null
}
```

---

# AI Services

Issue Analysis

Duplicate Detection

Priority Classification

Severity Classification

Department Classification

Citizen Chat

Authority Assistant

Issue Summary

Resolution Suggestions

Image Validation

---

# Admin AI Dashboard

Display

Provider Status

Current Provider

Current Model

Latency

Success Rate

Failure Rate

Daily Usage

Request Count

Health Status

---

# Security

API Keys in Environment Variables

Never expose API keys

Server-side AI calls only

Sanitize prompts

Validate uploads

Audit all AI requests

---

# Future Expansion

New providers require only

New Adapter

↓

Register Provider

↓

Set Priority

↓

Ready

No changes required in AI Manager.

---

# Non-Negotiable Rules

No Direct Provider Calls

No Fake Responses

No Hardcoded AI Output

Always Validate Responses

Always Log Requests

Always Use AI Manager

Always Support Failover

Always Return Standard JSON

---

# Deliverables

✓ AI Manager

✓ Provider Registry

✓ Provider Adapters

✓ Prompt Manager

✓ Response Validator

✓ Health Monitor

✓ Cache Manager

✓ Retry Strategy

✓ Failover Strategy

✓ AI Logging

✓ Admin AI Dashboard

✓ Future Provider Support

---

# End of Document
