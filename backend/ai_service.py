
import os
import json
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY is missing. Check your .env file.")

client = genai.Client(api_key=API_KEY)


def analyze_with_ai(description):
    prompt = f"""
You are BriefReady, an AI project brief analyzer.

Analyze this client request carefully:

{description}

Return ONLY valid JSON using this exact structure:

{{
  "confirmedRequirements": [
    {{
      "label": "A clearly stated requirement",
      "evidence": "Exact phrase copied from the original request",
      "category": "del"
    }}
  ],
  "unclearPoints": [
    {{
      "phrase": "Unclear phrase",
      "reason": "Why clarification is needed",
      "sent": false
    }}
  ],
  "missingInformation": [
    {{
      "label": "Information that is missing",
      "chk": "A checklist item",
      "key": "budget"
    }}
  ],
  "checklist": [
    {{
      "t": "A useful project checklist item",
      "d": false
    }}
  ],
  "clientQuestions": [
    {{
      "p": "HIGH",
      "q": "A relevant question for the client"
    }}
  ],
  "summary": "A short summary of the project"
}}

CATEGORY VALUES:
- del = deliverables
- num = quantities or number of pages/screens
- feat = features
- plat = platform or technology
- deadline = deadline
- budget = budget
- aud = target audience
- content = content or asset ownership

MISSING INFORMATION KEYS:
done, formats, design, approver, hosting, revisions,
budget, deadline, audience, content.


RULES:
1. Carefully inspect every sentence for vague, incomplete,
   ambiguous, or subjective wording.

2. Identify vague phrases such as:
   "modern", "attractive", "professional", "user-friendly",
   "soon", "reasonable budget", "some features",
   "better than competitors".

3. For every unclear phrase, add an entry to unclearPoints.
   Explain exactly why it needs clarification.

4. Generate relevant clientQuestions for the unclear points
   and missing information.

5. Questions must be specific and useful, not generic.

6. Do not leave unclearPoints empty when the request
   contains genuinely vague wording.

7. Do not leave clientQuestions empty when important
   project decisions are missing.

8. Do not invent facts or mark assumptions as confirmed.

9. Return valid JSON only, without Markdown code fences.

"""

    print("Sending request to Gemini...", flush=True)

    response = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=prompt
    )

    print("Gemini response received!", flush=True)

    result = response.output_text.strip()

    if result.startswith("```"):
        result = result.split("\n", 1)[1].rsplit("```", 1)[0].strip()

    return json.loads(result)
