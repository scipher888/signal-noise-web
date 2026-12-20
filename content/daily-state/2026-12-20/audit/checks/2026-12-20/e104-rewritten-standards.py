import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e104-rewritten-standards', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Safety departures', 'quote': 'security standards get rewritten days before shipping'}


def check(ctx):
    return ctx.support_or_contradict('safety', r'security standards were rewritten days before shipping', r'About eight days before the release.*Anthropic relaxed at least one part of its security standards', 'NPR attributes one instance of partial relaxation to a former employee; it does not establish a general practice.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
