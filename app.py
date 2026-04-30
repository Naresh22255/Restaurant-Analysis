import json
import os

import gradio as gr
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, ValidationError

# Load environment variables from .env
load_dotenv()


class OperationsReport(BaseModel):
    summary: list[str]
    problems: list[str]
    recommendations: list[str]


def format_section(title: str, items: list[str]) -> str:
    """Format a report section with bullet points."""
    if not items:
        return f"{title}\n- None provided"
    bullets = "\n".join(f"- {item}" for item in items)
    return f"{title}\n{bullets}"


def analyze_operations_note(note: str) -> str:
    """Analyze a free-text operations note and return a formatted report."""
    if not note or not note.strip():
        return "Please paste an operations note to analyze."

    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key or api_key == "your-openai-api-key-here":
        return (
            "OPENAI_API_KEY is missing. Please create/update your .env file "
            "with a valid API key, then try again."
        )

    client = OpenAI(api_key=api_key)

    prompt = f"""
You are an operations analyst for restaurant managers.
Analyze the following daily note and produce a structured report.

Note:
{note}

Return JSON with this exact shape:
{{
  "summary": ["bullet 1", "bullet 2"],
  "problems": ["problem 1", "problem 2"],
  "recommendations": ["rec 1", "rec 2"]
}}

Respond ONLY with a valid JSON object. No explanation, no markdown, no extra text.
""".strip()

    try:
        response = client.responses.create(
            model="gpt-4o-mini",
            input=prompt,
            temperature=0.2,
        )

        raw_text = response.output_text.strip()
        parsed_json = json.loads(raw_text)
        report = OperationsReport.model_validate(parsed_json)

        return (
            f"{format_section('📋 SUMMARY:', report.summary)}\n\n"
            f"{format_section('⚠️ PROBLEMS:', report.problems)}\n\n"
            f"{format_section('✅ RECOMMENDATIONS:', report.recommendations)}"
        )

    except json.JSONDecodeError:
        return (
            "I could not read the AI response as valid JSON. "
            "Please try again with a clearer operations note."
        )
    except ValidationError:
        return (
            "The AI response did not match the expected report format. "
            "Please try again."
        )
    except Exception as exc:
        return f"Something went wrong while generating the report: {exc}"


interface = gr.Interface(
    fn=analyze_operations_note,
    inputs=gr.Textbox(
        label="Paste your operations note",
        placeholder=(
            "Example: Today sales were lower than expected. "
            "Only 2 staff during peak hours. Customers complained about long wait times."
        ),
        lines=8,
    ),
    outputs=gr.Textbox(label="AI Analysis Report", lines=16),
    title="🍔 AI Operations Assistant",
    description="Paste a daily operations note and get an instant structured report.",
)


if __name__ == "__main__":
    interface.launch(share=True)
