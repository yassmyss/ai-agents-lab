"""Salitre • bounded tool selection, with a deterministic baseline."""
import argparse
import json
from urllib.request import Request, urlopen

CATALOG = {"foto": {"capacity": 12, "confirmed": 11},
           "video": {"capacity": 8, "confirmed": 8},
           "radio": {"capacity": 6, "confirmed": 7}}


def baseline(state):
    for key in ("capacity", "confirmed"):
        if key not in state:
            return key
    return "finish"


def ollama(state, model):
    task = ("Choose the next action to calculate free seats. Read capacity and "
            "confirmed once each, in either order. Finish only with both. "
            "Return JSON with one key action. Observations: " + json.dumps(state))
    schema = {"type": "object", "properties": {"action": {"type": "string",
              "enum": ["capacity", "confirmed", "finish"]}}, "required": ["action"]}
    body = {"model": model, "format": schema, "stream": False,
            "messages": [{"role": "user", "content": task}]}
    req = Request("http://127.0.0.1:11434/api/chat", json.dumps(body).encode(),
                  {"Content-Type": "application/json"})
    with urlopen(req, timeout=60) as response:
        return json.loads(json.load(response)["message"]["content"])["action"]


def run(course, choose=baseline, limit=3):
    observed, trace = {}, []

    def result(status, seats=None):
        return dict(course=course, status=status, seats=seats, trace=trace)

    if course not in CATALOG:
        return result("unknown")
    for step in range(min(limit, 3)):
        try:
            action = choose(observed.copy())
        except (OSError, ValueError, KeyError, TypeError):
            return result("model_error")
        if action not in ("capacity", "confirmed", "finish"):
            return result("denied")
        trace.append({"step": step + 1, "action": action})
        if action == "finish":
            if len(observed) != 2:
                return result("incomplete")
            free = observed["capacity"] - observed["confirmed"]
            if free < 0:
                return result("review")
            return result("draft" if free else "full", free)
        if action in observed:
            return result("repeat")
        value = CATALOG[course].get(action)
        if type(value) is not int or value < 0:
            return result("bad_data")
        observed[action] = trace[-1]["value"] = value
    return result("limit")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("course", nargs="?", default="foto")
    parser.add_argument("--model", help="Installed local Ollama model")
    args = parser.parse_args()
    policy = (lambda s: ollama(s, args.model)) if args.model else baseline
    print(json.dumps(run(args.course, policy), indent=2))
