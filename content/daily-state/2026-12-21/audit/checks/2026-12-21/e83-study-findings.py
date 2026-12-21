import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e83-study-findings', 'artifact': 'episode', 'type': 'attribution', 'story': 'Weight-space programming', 'quote': 'the authors found weight-space edits mostly rescale one or two formatting or end-of-turn tokens, matching zero-training constrained decoding while transferring poorly across tasks'}


def check(ctx):
    q = ctx.find('weight', r'WSP gains come mostly from rescaling the embeddings of one or two tokens')
    return ctx.fail('weight', q, 'The ablation attributes most gains to rescaling those embeddings; it does not say most edits consist of that rescaling.') if q else ctx.need('weight', None, 'Check the scope of the ablation, decoding comparison, and transfer result.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
