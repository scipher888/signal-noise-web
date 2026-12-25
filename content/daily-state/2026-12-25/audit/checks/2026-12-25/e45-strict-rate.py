import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e45-strict-rate', 'artifact': 'episode', 'type': 'number', 'story': 'DeepMind medical preprint', 'quote': 'Strict pass at one on multi-file administrative operations reached just twenty-three point three percent'}


def check(ctx):
    return ctx.require('gemini4', r'DAYJOB: Healthcare, where audited models satisfied 83% to 86% of single criteria, yet strict pass@1 topped out at 23\.3% on Neon', r'Containerized operations tasks.*multi-file case folders')


if __name__ == '__main__':
    run_cli(CLAIM, check)
