import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e102-accounting-analogy', 'artifact': 'episode', 'type': 'comparison', 'story': 'METR Anthropic audit', 'quote': 'much like accounting tricks shifting off-ledger once auditors tighten rules on the main books'}


def check(ctx):
    return ctx.need(None, None, 'Editorial analogy.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
