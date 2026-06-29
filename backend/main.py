from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import anthropic
import os
from dotenv import load_dotenv
import re

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

class ClientIntake(BaseModel):
    description: str
    location: str

class NoteRequest(BaseModel):
    name: str
    description: str
    programs: list[str]

@app.post("/assess")
def assess_client(intake: ClientIntake):
    message = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=1500,
        messages=[{
            "role": "user",
            "content": f"""You are an expert social services intake coordinator at a food bank in {intake.location}.

A client has described their situation: "{intake.description}"

Assess this client and provide:

URGENCY: [CRITICAL, HIGH, or STANDARD]
URGENCY_REASON: [One sentence why]

PROGRAMS:
PROGRAM: [Program name]
ELIGIBLE: [YES, LIKELY, or CHECK]
ACTION: [Exactly what they need to do to apply, one sentence]
TIMELINE: [How fast they can get help]

List 4-6 programs. Separate each with a blank line.

IMMEDIATE_NEEDS:
NEED: [specific item or service needed right now]

List 2-4 immediate needs.

NOTES: [2-3 sentences of important context for the case worker]

No markdown, no asterisks, plain text only."""
        }]
    )
    
    raw = message.content[0].text
    result = parse_assessment(raw)
    return result

def parse_assessment(raw: str) -> dict:
    lines = raw.strip().split('\n')
    result = {
        "urgency": "STANDARD",
        "urgency_reason": "",
        "programs": [],
        "immediate_needs": [],
        "notes": "",
        "raw": raw
    }
    
    current_program = {}
    in_programs = False
    in_needs = False
    
    for line in lines:
        line = line.strip()
        if not line:
            if current_program and 'name' in current_program:
                result["programs"].append(current_program)
                current_program = {}
            continue
            
        if line.startswith("URGENCY:") and "REASON" not in line:
            result["urgency"] = line.split(":", 1)[1].strip()
        elif line.startswith("URGENCY_REASON:"):
            result["urgency_reason"] = line.split(":", 1)[1].strip()
        elif line.startswith("PROGRAMS:"):
            in_programs = True
            in_needs = False
        elif line.startswith("IMMEDIATE_NEEDS:"):
            if current_program and 'name' in current_program:
                result["programs"].append(current_program)
                current_program = {}
            in_programs = False
            in_needs = True
        elif line.startswith("NOTES:"):
            if current_program and 'name' in current_program:
                result["programs"].append(current_program)
                current_program = {}
            in_programs = False
            in_needs = False
            result["notes"] = line.split(":", 1)[1].strip()
        elif in_programs:
            if line.startswith("PROGRAM:"):
                if current_program and 'name' in current_program:
                    result["programs"].append(current_program)
                current_program = {"name": line.split(":", 1)[1].strip()}
            elif line.startswith("ELIGIBLE:"):
                current_program["eligible"] = line.split(":", 1)[1].strip()
            elif line.startswith("ACTION:"):
                current_program["action"] = line.split(":", 1)[1].strip()
            elif line.startswith("TIMELINE:"):
                current_program["timeline"] = line.split(":", 1)[1].strip()
        elif in_needs:
            if line.startswith("NEED:"):
                result["immediate_needs"].append(line.split(":", 1)[1].strip())
    
    if current_program and 'name' in current_program:
        result["programs"].append(current_program)
    
    return result

@app.post("/generate-note")
def generate_note(req: NoteRequest):
    message = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=400,
        messages=[{
            "role": "user",
            "content": f"""Write a professional case note for a food bank intake coordinator.

Client situation: {req.description}
Programs identified: {", ".join(req.programs)}

Write a 3-4 sentence professional case note that summarizes the client's situation, their immediate needs, and next steps. 
Use professional social work language. No client name needed. Start with "Client presents with..."."""
        }]
    )
    return {"note": message.content[0].text.strip()}

@app.get("/")
def root():
    return {"message": "PantryIQ API is running"}