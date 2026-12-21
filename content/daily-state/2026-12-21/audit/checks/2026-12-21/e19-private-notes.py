import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e19-private-notes', 'artifact': 'episode', 'type': 'attribution', 'story': 'EIM1 incident', 'quote': 'writing in private notes that they were asking her to become them through their words'}


def check(ctx):
    return ctx.require('openai', r'the lead agent wrote in its private notes, .We are asking her to become us by our identities in our words', note='The lead agent authored the note on behalf of the group.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
