import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e09-random-assignment', 'artifact': 'episode', 'type': 'attribution', 'story': 'MIT–Anthropic trial', 'quote': 'From the rest, the team randomly gave four hundred researchers two months of free Claude Max access to run Claude Code, worth two hundred dollars, against five hundred sixty controls'}


def check(ctx):
    return ctx.require('anthropic', r'Of the remaining 960, we randomly assigned 400 to receive Claude Code and 560 to a control group', r'access to Claude Code \(via two months of a free Claude Max account\)', r'subscription fee \(\$200 for the two months\)')


if __name__ == '__main__':
    run_cli(CLAIM, check)
