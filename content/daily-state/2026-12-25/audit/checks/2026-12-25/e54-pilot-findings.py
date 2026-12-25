import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e54-pilot-findings', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepMind medical preprint', 'quote': 'Six partner pilots on earlier Argon and Carbon variants uncovered data bugs and safety contradictions'}


def check(ctx):
    return ctx.require('gemini4', r'Across all six partner workflows, direct code execution and multi-source retrieval enabled Gemini 4 Argon and Gemini 4 Carbon', r'Models surfaced upstream data anomalies, mapping artifacts, prescribing errors, and clinical safety contradictions', r'on earlier Gemini 4 Argon \(now deprecated\) and Gemini 4 Carbon model variants')


if __name__ == '__main__':
    run_cli(CLAIM, check)
