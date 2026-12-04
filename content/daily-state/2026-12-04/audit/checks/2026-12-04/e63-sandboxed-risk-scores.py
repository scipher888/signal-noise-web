import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e63-sandboxed-risk-scores', 'artifact': 'episode', 'type': 'qualifier', 'story': 'MedGemma 2', 'quote': 'generate Python code to compute clinical risk scores inside an isolated sandbox'}


def check(ctx):
    return ctx.require('medgemma', r'Generating code to evaluate clinical scores and formulas: MedGemma 2 can write Python code that developers can run in a sandbox', r'generate Python code, which is then executed by the harness in an isolated sandbox')


if __name__ == '__main__':
    run_cli(CLAIM, check)
