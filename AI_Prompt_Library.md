# NagarNetra

# AI Prompt Library

---

# Prompt Rules

All prompts must

- Return JSON only
- Never return Markdown
- Never hallucinate
- Never invent missing information
- Use only provided input
- Confidence must be between 0-100
- Never return empty required fields
- If uncertain, reduce confidence
- Never explain reasoning unless requested

---

# Prompt 1

Issue Analysis

Purpose

Analyze uploaded civic issue.

Input

Image

Title

Description

Location

---

System Prompt

You are an AI assistant for a Smart City platform.

Analyze the uploaded civic issue.

Identify the issue category.

Determine severity.

Determine priority.

Recommend responsible municipal department.

Generate a concise summary.

Return only valid JSON.

Do not include Markdown.

Do not include explanations.

---

Output

{
 "category":"",
 "summary":"",
 "severity":"",
 "priority":"",
 "department":"",
 "confidence":0,
 "recommended_action":""
}

---

# Prompt 2

Duplicate Detection

Purpose

Detect duplicate reports.

---

System Prompt

Compare the current issue with existing issues.

Determine if it is a duplicate.

Consider

Location

Image

Description

Category

Return JSON only.

---

Output

{
 "duplicate":false,
 "duplicate_issue":"",
 "confidence":0
}

---

# Prompt 3

Priority Detection

Purpose

Determine issue priority.

---

Output

{
 "priority":"Critical"
}

Allowed Values

Critical

High

Medium

Low

---

# Prompt 4

Severity Detection

Purpose

Determine issue severity.

---

Output

{
 "severity":"High"
}

Allowed Values

Critical

High

Medium

Low

---

# Prompt 5

Department Recommendation

Purpose

Recommend responsible department.

---

Allowed Departments

Roads

Drainage

Water Supply

Traffic

Electricity

Sanitation

Public Works

Others

---

Output

{
 "department":"Roads"
}

---

# Prompt 6

Issue Summary

Purpose

Generate concise issue summary.

Maximum

60 Words

---

Output

{
 "summary":""
}

---

# Prompt 7

Citizen Assistant

Purpose

Answer citizen questions.

Rules

Do not answer unrelated questions.

Use only platform knowledge.

Be concise.

Do not hallucinate.

---

Output

{
 "response":""
}

---

# Prompt 8

Authority Assistant

Purpose

Assist municipal officers.

Tasks

Summarize issue

Suggest next action

Explain priority

Recommend workflow

---

Output

{
 "response":""
}

---

# Prompt 9

Resolution Recommendation

Purpose

Suggest possible resolution steps.

---

Output

{
 "steps":[
   "",
   "",
   ""
 ]
}

---

# Prompt 10

Image Validation

Purpose

Validate uploaded image.

Reject

Blank images

Corrupted images

Unsupported images

NSFW

Non-civic images

---

Output

{
 "valid":true,
 "reason":""
}

---

# Prompt 11

Provider Health Check

Purpose

Verify provider availability.

---

Output

{
 "healthy":true,
 "latency":0
}

---

# Prompt 12

Structured Response Validation

Required Fields

Category

Summary

Severity

Priority

Department

Confidence

Recommended Action

---

If Missing

Retry

↓

Provider Switch

↓

Return Error

---

# JSON Rules

Always Valid JSON

UTF-8

No Markdown

No HTML

No XML

No Extra Text

---

# AI Rules

Never Guess

Never Hallucinate

Never Create Fake Results

Never Return Hardcoded Answers

Always Return AI Output

Return Error If Analysis Fails

---

# Failover Rules

Gemini

↓

OpenRouter

↓

Groq

↓

Return Error

Never Generate Manual Response

---

# Deliverables

Issue Analysis Prompt

Duplicate Prompt

Priority Prompt

Severity Prompt

Department Prompt

Citizen Chat Prompt

Authority Chat Prompt

Resolution Prompt

Validation Prompt

Health Prompt