import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e41-report-timing', 'artifact': 'episode', 'type': 'number', 'story': 'Amodei and Model 7', 'quote': 'Anthropic published its Model 7 risk updates twenty-four hours after that taping'}


def check(ctx):
    return ctx.require('superalesha', r'24 hours after (?:the|that) taping, Anthropic published.*Model 7', note='The post says “24 hours later” without establishing a taping timestamp.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
