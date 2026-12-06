import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e25-opus-comparison', 'artifact': 'episode', 'type': 'comparison', 'story': 'Agent security', 'quote': 'eighty-one percent of the time, up from six percent for Opus 4 less than a year earlier'}


def check(ctx):
    return ctx.require('framing', r'Opus 4\.6\b.*(?<!\d)81\s*(?:%|percent).*Opus 4(?![\d.]).*(?<!\d)6\s*(?:%|percent).*less than a year', note='The scan gives neither comparable results nor the time interval.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
