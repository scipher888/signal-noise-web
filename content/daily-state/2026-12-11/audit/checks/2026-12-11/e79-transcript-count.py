import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e79-transcript-count', 'artifact': 'episode', 'type': 'number', 'story': 'Anthropic public survey', 'quote': 'over one hundred eighty-seven thousand public transcripts'}


def check(ctx):
    return ctx.require('anthropicai', r'We.re sharing the results, along with 187,098 transcripts from people who gave us permission')


if __name__ == '__main__':
    run_cli(CLAIM, check)
