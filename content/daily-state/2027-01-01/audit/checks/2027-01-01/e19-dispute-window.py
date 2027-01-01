import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-dispute-window', 'artifact': 'episode', 'type': 'number', 'story': 'Anthropic privacy', 'quote': 'fresh disputes surfaced over the past twenty-four hours'}


def check(ctx):
    return ctx.need('tony_davis_x', ctx.find('tony_davis_x', r'Today, my @OpenAI Dot'), 'Today in a post does not establish a rolling 24-hour window for multiple disputes.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
