import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e30-neelesh-musk', 'artifact': 'episode', 'type': 'attribution', 'story': 'Grok distillation', 'quote': "Neelesh's X summary reports Musk said he cut Anthropic off over data ownership and Tesla signed a long-term deal"}


def check(ctx):
    return ctx.require('gadi_neelesh', r'@gadi_neelesh:', r'Elon Musk disputed the account, saying: .They did not cut us off, I cut them off', r'He attributed the disagreement to data ownership and said Tesla subsequently signed a long-term agreement with Anthropic')


if __name__ == '__main__':
    run_cli(CLAIM, check)
