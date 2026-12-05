import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e06-pachocki-curve', 'artifact': 'episode', 'type': 'attribution', 'story': 'Anthropic disclosures', 'quote': "OpenAI Chief Scientist Jakub Pachocki, who shared OpenAI's loss curve last month"}


def check(ctx):
    return ctx.require('anthropic', r'Last month Jakub Pachocki, OpenAI[’\x27]s Chief Scientist, published OpenAI[’\x27]s pretraining loss trend over time')


if __name__ == '__main__':
    run_cli(CLAIM, check)
