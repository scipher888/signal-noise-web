import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e16-intended-combat', 'artifact': 'episode', 'type': 'attribution', 'story': 'Moscow recruitment', 'quote': 'intending to send recruits from countries like Zimbabwe, the Democratic Republic of Congo, and Ecuador into combat in Ukraine'}


def check(ctx):
    return ctx.require('russia', r'targeted economically vulnerable job seekers.*Zimbabwe, the Democratic Republic of Congo, and Ecuador', r'based on the records we reviewed.*recruits were meant to be enlisted as frontline soldiers', r'recruit foreign nationals into one-year contracts with the Russian Armed Forces to support the war against Ukraine')


if __name__ == '__main__':
    run_cli(CLAIM, check)
