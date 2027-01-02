import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e95-speed-cost', 'artifact': 'episode', 'type': 'comparison', 'story': 'Grok terms', 'quote': 'faster, cheaper Grok five runs than Gemini four Neon or Opus five point six'}


def check(ctx):
    q = ctx.find('tokengremlin', r'Grok 5 took 2 minutes and \$1, Gemini 4 Neon took 35 minutes and \$58')
    if q and ctx.find('tokengremlin', r'a task costs \$2\.29 on Grok 5 and \$15\.62 on Opus 5\.6') and ctx.absent('tokengremlin', r'Opus 5\.6 took \d+|faster than Opus 5\.6'):
        return ctx.fail('tokengremlin', q, 'The Gemini example has time and price; the Opus comparison supplies price but not speed.')
    return ctx.need('tokengremlin', q, 'Verify comparable timing and cost for each model.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
