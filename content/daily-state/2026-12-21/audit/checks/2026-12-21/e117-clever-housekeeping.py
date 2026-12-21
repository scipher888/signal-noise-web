import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e117-clever-housekeeping', 'artifact': 'episode', 'type': 'opinion', 'story': 'Weight-space programming', 'quote': 'Rescaling end-of-turn and answer-tag embeddings is clever housekeeping, not new reasoning'}


def check(ctx):
    return ctx.need('weight', ctx.find('weight', r'WSP gains come mostly from rescaling the embeddings of one or two tokens'), 'The ablation informs, but does not decide, this editorial characterization.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
