import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e143-rounded-strict-rate', 'artifact': 'episode', 'type': 'number', 'story': 'DeepMind medical preprint', 'quote': 'twenty-three percent strict completion on multi-file administrative operations'}


def check(ctx):
    return ctx.require('gemini4', r'DAYJOB: Healthcare, where audited models satisfied 83% to 86% of single criteria, yet strict pass@1 topped out at 23\.3% on Neon', r'Containerized operations tasks.*multi-file case folders', note='23.3% rounds to 23%; this applies to DAYJOB, not all administrative tasks.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
