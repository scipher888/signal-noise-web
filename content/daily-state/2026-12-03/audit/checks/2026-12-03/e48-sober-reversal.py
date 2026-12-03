import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e48-sober-reversal', 'artifact': 'episode', 'type': 'opinion', 'story': 'Reaction on X', 'quote': "Cloudflare's chief came back with a sober reversal"}


def check(ctx):
    return ctx.need('binji_x', ctx.find('binji_x', r'CEO came back and said do not ignore this'), 'Whether the later statement was sober or a reversal requires interpretation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
