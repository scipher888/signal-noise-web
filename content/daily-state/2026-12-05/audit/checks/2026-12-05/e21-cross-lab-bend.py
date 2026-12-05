import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e21-cross-lab-bend', 'artifact': 'episode', 'type': 'comparison', 'story': 'Loss as a safety gate', 'quote': 'a similar downward bend in pretraining loss across OpenAI, Anthropic, and frontier open-weight models alike'}


def check(ctx):
    q = ctx.find('anthropic', r'The two labs[’\x27] pretraining loss curves have rather different shapes')
    return ctx.need('anthropic', q, 'Different overall shapes do not rule out a shared local bend. The supplied comparison does not establish the open-weight trend.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
