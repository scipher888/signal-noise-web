import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e138-trust-and-access', 'artifact': 'episode', 'type': 'opinion', 'story': 'AI leadership', 'quote': 'Trust now hinges on transparent terms of access, from how desktop clients behave to who controls the scientific commons.'}


def check(ctx):
    return ctx.need(None, None, 'Editorial synthesis, not a directly testable source claim.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
