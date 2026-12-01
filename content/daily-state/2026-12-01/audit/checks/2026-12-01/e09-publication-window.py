import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e09-publication-window', 'artifact': 'episode', 'type': 'number', 'story': 'Shared Work', 'quote': 'An essay and a code prototype from the past twenty-four hours'}


def check(ctx):
    q = ctx.find('btaylor2', r'I found time for a personal project this Thanksgiving')
    return ctx.need('btaylor2', q, 'A holiday reference and an essay date do not establish both release timestamps within a rolling 24-hour window.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
