import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't06-still-awaits', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Foldseek patent filings', 'quote': 'still awaits'}


def check(ctx):
    return ctx.require('steinegger', r'Steinegger says he applied on the day it opened and still doesn.t have access', note='Self-reported lack of access as of the article.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
