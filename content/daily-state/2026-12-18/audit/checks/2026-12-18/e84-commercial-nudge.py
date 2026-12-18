import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e84-commercial-nudge', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude Conjectures', 'quote': 'Tying grants to Claude Team plans is a clear commercial nudge'}


def check(ctx):
    return ctx.need('claude', ctx.find('claude', r'access to Claude through either Claude Enterprise or Team Plan'), 'Commercial intent or effect is an interpretation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
