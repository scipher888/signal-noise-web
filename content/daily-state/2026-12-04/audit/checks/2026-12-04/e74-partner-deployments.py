import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e74-partner-deployments', 'artifact': 'episode', 'type': 'attribution', 'story': 'MedGemma 2', 'quote': "earlier MedGemma deployments like Jacaranda Health's two-way maternal SMS service in Tanzania and triage tools at AIIMS in New Delhi"}


def check(ctx):
    return ctx.require('medgemma', r'Jacaranda Health.*(?:two-way|bidirectional).*SMS.*Tanzania|Tanzania.*Jacaranda Health.*(?:two-way|bidirectional).*SMS', r'AIIMS.*New Delhi.*triage|triage.*AIIMS.*New Delhi', note='General references to partner deployments do not verify the names, locations or workflows.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
