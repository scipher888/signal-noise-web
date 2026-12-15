import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e22-way-testimonial', 'artifact': 'episode', 'type': 'attribution', 'story': 'Skydive', 'quote': 'Steve Way said at thirty-five he regained something lost forever'}


def check(ctx):
    return ctx.require('openai', r'(?:Steve Way.*(?:at 35|at thirty-five).*lost forever|(?:at 35|at thirty-five).*lost forever.*Steve Way)', note='The profile alone does not establish this testimonial.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
