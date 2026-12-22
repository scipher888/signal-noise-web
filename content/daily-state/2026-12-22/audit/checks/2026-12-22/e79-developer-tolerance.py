import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e79-developer-tolerance', 'artifact': 'episode', 'type': 'opinion', 'story': 'Claude release', 'quote': 'Developers tolerate clear safety lines, not feeling managed by a landlord who fears competition'}


def check(ctx):
    return ctx.need('anthropic22', ctx.find('anthropic22', r'widespread criticism that Anthropic.s limits boil down to intentionally kneecapping competitors'), 'The cited criticism does not establish universal developer attitudes or Anthropic’s motive.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
