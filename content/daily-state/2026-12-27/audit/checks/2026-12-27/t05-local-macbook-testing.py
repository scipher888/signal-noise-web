import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't05-local-macbook-testing', 'artifact': 'takeaways', 'type': 'qualifier', 'story': 'Open-model frontier gap', 'quote': 'runnable locally on a 48-gigabyte MacBook Pro'}


def check(ctx):
    return ctx.require('open', r'we ran a short.*coding agent task on a 48GB MacBook Pro', r'all three models completed the coding portion within the allotted hour', note='Verified for the tested models, not every model under 40 billion.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
