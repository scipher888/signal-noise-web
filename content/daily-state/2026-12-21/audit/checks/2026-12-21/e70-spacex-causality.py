import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e70-spacex-causality', 'artifact': 'episode', 'type': 'comparison', 'story': 'AI household spending', 'quote': "May's SpaceX compute deal lowered its earlier peak"}


def check(ctx):
    return ctx.support_or_contradict('a16z', r'(?!)', r'The rise and fall of Claude \$/payer seems to track.*the May compute deal with SpaceX', 'The newsletter offers a tentative explanation for a decline from the peak, not an established causal finding.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
