# backend/tools/python_executor.py

import subprocess
import tempfile
import base64
import os
from textwrap import indent

def run_python_sandbox(code: str):
    """
    Executes Python code inside an isolated wrapper.
    Prevents indentation errors and supports chart output.
    """

    with tempfile.NamedTemporaryFile(delete=False, suffix=".py") as tf:
        base = tf.name
        chart_path = base + "_chart.png"

        wrapped = f"""
import matplotlib
matplotlib.use('Agg')
import traceback

def __user_code__():
{indent(code, '    ')}

try:
    __user_code__()
except Exception:
    traceback.print_exc()

try:
    import matplotlib.pyplot as plt
    plt.savefig(r'{chart_path}')
except Exception:
    pass
"""

        tf.write(wrapped.encode())
        filepath = tf.name

    proc = subprocess.Popen(
        ["python", filepath],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    out, err = proc.communicate(timeout=20)

    chart_base64 = None
    if os.path.exists(chart_path):
        with open(chart_path, "rb") as img:
            chart_base64 = base64.b64encode(img.read()).decode()
        os.remove(chart_path)

    os.remove(filepath)

    return out.decode() + err.decode(), chart_base64
