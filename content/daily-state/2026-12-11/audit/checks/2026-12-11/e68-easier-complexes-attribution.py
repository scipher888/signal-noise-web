import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e68-easier-complexes-attribution', 'artifact': 'episode', 'type': 'attribution', 'story': 'OpenAI cryo-EM benchmark', 'quote': 'OpenAI notes Astra excelled mainly on simpler complexes'}


def check(ctx):
    return ctx.require('openai', r'Astra has mainly shown expert-level performance on easier complexes')


if __name__ == '__main__':
    run_cli(CLAIM, check)
