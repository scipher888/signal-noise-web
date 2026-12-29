import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't10-filter-pause-reason', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Foldseek patent filings', 'quote': 'over safety-filter pauses'}


def check(ctx):
    return ctx.require('steinegger', r'will stop using Claude in his laboratory because its safety filters keep interrupting legitimate research', r'he got a .Paused. message saying the question had triggered a safety filter')


if __name__ == '__main__':
    run_cli(CLAIM, check)
