import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e11-input-price', 'artifact': 'episode', 'type': 'number', 'story': 'Gemini Titanium', 'quote': 'six dollars per million input tokens'}


def check(ctx):
    return ctx.require('gemini', r'Titanium is priced at \$6 per million input tokens')


if __name__ == '__main__':
    run_cli(CLAIM, check)
