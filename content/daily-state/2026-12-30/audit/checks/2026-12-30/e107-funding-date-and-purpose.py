import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e107-funding-date-and-purpose', 'artifact': 'episode', 'type': 'attribution', 'story': 'Discovery Loop', 'quote': 'announced a one point two billion dollar seed round in December to automate machine learning research, engineering, and chip design'}


def check(ctx):
    return ctx.require('jeff', r'Automating machine learning research, ML engineering, and chip design with a 43-person founding team \(\$1\.2B seed round announced Dec 2026\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
