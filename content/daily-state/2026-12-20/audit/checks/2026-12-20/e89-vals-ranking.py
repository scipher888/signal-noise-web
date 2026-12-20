import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e89-vals-ranking', 'artifact': 'episode', 'type': 'comparison', 'story': 'API costs and quotas', 'quote': 'Vals Index ranks Claude higher'}


def check(ctx):
    return ctx.support_or_contradict('claude', r'Vals\s+Index ranks Claude (?:higher|above)', r'Vals\s+Index ranks Claude more competitively', 'The source gives relative competitiveness, not a specific higher rank.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
