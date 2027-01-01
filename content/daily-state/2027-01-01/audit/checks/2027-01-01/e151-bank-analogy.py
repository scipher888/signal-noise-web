import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e151-bank-analogy', 'artifact': 'episode', 'type': 'comparison', 'story': 'OpenAI telemetry', 'quote': 'Like bank payment rails that block raw credentials before a message can leave the building'}


def check(ctx):
    return ctx.need(None, None, 'Analogy; no payment-rail specification is supplied.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
