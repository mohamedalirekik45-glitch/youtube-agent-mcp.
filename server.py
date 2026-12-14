
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("YouTube Agent")

@mcp.tool()
def score_hook(hook: str) -> dict:
    """Evaluate a YouTube video hook."""
    words = hook.split()
    score = 50

    if 5 <= len(words) <= 20:
        score += 20

    if "?" in hook:
        score += 10

    if any(word.lower() in hook.lower()
           for word in ["secret", "why", "how", "never", "truth"]):
        score += 10

    score = min(score, 100)

    return {
        "hook": hook,
        "score": score,
        "word_count": len(words),
        "suggestion": (
            "Good hook!" if score >= 70
            else "Try making it more interesting and specific."
        )
    }

if __name__ == "__main__":
    mcp.run()
  
