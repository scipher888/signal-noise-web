import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-awareness-legibility', 'artifact': 'episode', 'type': 'comparison', 'story': 'Loss as a safety gate', 'quote': 'stronger models also show higher evaluation awareness and degraded chain-of-thought legibility'}


def check(ctx):
    q = ctx.find('anthropic', r'Among the four models in Figure 4, legibility shows no trend with size')
    if q:
        return ctx.fail('anthropic', q, 'The audit does not show decreasing legibility with increasing size; the reported degradation compares the group with earlier models.')
    return ctx.need('anthropic', None, 'Verify the legibility trend separately from evaluation awareness.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
