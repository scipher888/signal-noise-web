import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e111-banking-telecom-history', 'artifact': 'episode', 'type': 'comparison', 'story': 'Gemini breach', 'quote': 'Across banking and telecom history, compliance hurdles built around incumbent scale routinely freeze out smaller challengers'}


def check(ctx):
    return ctx.need(None, None, 'No supplied banking or telecom evidence establishes this historical generalization.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
