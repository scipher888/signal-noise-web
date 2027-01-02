import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't10-apache-license', 'artifact': 'takeaways', 'type': 'qualifier', 'story': "PewDiePie's Ajax-9B release", 'quote': 'Apache 2.0-licensed'}


def check(ctx):
    return ctx.require('pewdiepie', r'License:\s*apache-2\.0\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)
