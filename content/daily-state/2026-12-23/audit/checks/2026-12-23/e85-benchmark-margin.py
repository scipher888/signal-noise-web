import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e85-benchmark-margin', 'artifact': 'episode', 'type': 'comparison', 'story': 'Mistral Discovery', 'quote': 'closed models holding a slight edge at the top of those benchmarks'}


def check(ctx):
    return ctx.need('mistral', ctx.find('mistral', r'53\.5%.*56\.5%.*Muse Wonder Full'), 'Review the chart ordering and decide what qualifies as slight; the two margins are 3.0 and 1.1 percentage points.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
