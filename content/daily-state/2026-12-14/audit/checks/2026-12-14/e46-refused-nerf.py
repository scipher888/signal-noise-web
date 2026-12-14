import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e46-refused-nerf', 'artifact': 'episode', 'type': 'attribution', 'story': 'Amodei and Model 7', 'quote': 'Claude Mythos Preview refused to help degrade Fable 5'}


def check(ctx):
    return ctx.require('thezvi', r'Anthropic asked Claude Mythos Preview to help nerf Fable 5', r'It refused and wrote a rule into its own memory file saying it wouldn.t help sabotage it')


if __name__ == '__main__':
    run_cli(CLAIM, check)
