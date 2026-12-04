"""Ek chhota wrapper LLM call ke liye. MOCK=1 set karo to bina API key ke pipeline test ho jayegi."""
import os
import zlib

MODEL = os.environ.get("MODEL", "claude-sonnet-5-5")
MOCK = os.environ.get("MOCK") == "1"


def ask(system: str, user: str, max_tokens: int = 500) -> str:
    if MOCK:
        return _mock(system, user)
    if not os.environ.get("ANTHROPIC_API_KEY"):
        raise SystemExit("ANTHROPIC_API_KEY set nahi hai. Pehle: export ANTHROPIC_API_KEY=your_key (ya test ke liye MOCK=1)")
    import anthropic  # import yahin taaki MOCK mode me install zaruri na ho
    client = anthropic.Anthropic()  # ANTHROPIC_API_KEY env variable se key leta hai
    resp = client.messages.create(
        model=MODEL,
        max_tokens=max_tokens,
        system=system,
        messages=[{"role": "user", "content": user}],
    )
    return "".join(b.text for b in resp.content if b.type == "text")


def _mock(system: str, user: str) -> str:
    # Sirf pipeline test karne ke liye, asli judging nahi.
    if "JSON" in system:
        verdict = "pass" if zlib.crc32(user.encode()) % 3 else "fail"
        return '{"verdict": "%s", "reason": "mock judge (test mode)"}' % verdict
    return "MOCK ANSWER: " + user[:60]
