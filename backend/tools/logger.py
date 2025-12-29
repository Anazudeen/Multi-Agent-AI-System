# backend/tools/logger.py -- Logs each agent step into local file

import json


def log_step(step: dict):
    with open("agent_steps.log", "a") as f:
        f.write(json.dumps(step) + "\n")
