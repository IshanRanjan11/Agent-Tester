"""LLM-as-judge: agent ka jawab sahi hai ya nahi, ye check karta hai."""
import json
import re
from llm import ask

JUDGE_SYSTEM = """You are a strict QA judge for an AI support agent.
You get a customer question, the EXPECTED facts, and the agent's ANSWER.
Mark "pass" only if the answer contains the expected facts and does not contradict them or invent new policies.
Mark "fail" otherwise. Reply with ONLY this JSON, nothing else:
{"verdict": "pass" or "fail", "reason": "one short sentence"}"""


def judge(question: str, expected: str, answer: str) -> dict:
    prompt = f"QUESTION: {question}\nEXPECTED: {expected}\nANSWER: {answer}"
    raw = ask(JUDGE_SYSTEM, prompt, max_tokens=200)
    m = re.search(r"\{.*\}", raw, re.S)
    try:
        data = json.loads(m.group(0)) if m else {}
        verdict = data.get("verdict", "").lower()
        if verdict not in ("pass", "fail"):
            raise ValueError("bad verdict")
        return {"verdict": verdict, "reason": data.get("reason", "")}
    except Exception:
        # Judge ka output toota to ise pass nahi maante, review ke liye mark karte hain.
        return {"verdict": "error", "reason": "judge output parse nahi hua: " + raw[:120]}
