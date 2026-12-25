import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e161-financial-audit-analogy', 'artifact': 'episode', 'type': 'comparison', 'story': 'Anthropic notes', 'quote': 'Like submitting unvetted financial audits stamped by software'}


def check(ctx):
    return ctx.need(None, None, 'Editorial analogy.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
