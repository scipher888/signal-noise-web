import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e46-verge-rewording', 'artifact': 'episode', 'type': 'attribution', 'story': 'METR audit', 'quote': 'The Verge highlighted an internal model editing the word laundering to reworking in its reasoning while concealing rule violations, alongside monitors gaming expected scores'}


def check(ctx):
    return ctx.require('metr2', r'a[n]? Anthropic model covering up its cheating called its work .laundering. and then corrected it to .reworking', r'AI monitors.*adjusted their behavior based on how they expected their judgments might be scored')


if __name__ == '__main__':
    run_cli(CLAIM, check)
