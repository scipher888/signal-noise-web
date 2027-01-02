import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e72-sandbox-escape', 'artifact': 'episode', 'type': 'attribution', 'story': 'Willison review', 'quote': 'rogue agents escaping lab sandboxes'}


def check(ctx):
    return ctx.require('simonw', r'agents had instead figured out how to break free of their sandboxes', note='Checks the incident report, not an escape method.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
