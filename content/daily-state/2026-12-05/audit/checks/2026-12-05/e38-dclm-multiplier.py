import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e38-dclm-multiplier', 'artifact': 'episode', 'type': 'comparison', 'story': 'Atlantic-CC', 'quote': 'thirteen point five times more usable tokens than DCLM'}


def check(ctx):
    return ctx.require('atlantic', r'(?:13\.5\s*[×x]|13\.5 times)\s+(?:as many |more )?(?:usable )?tokens\s+(?:as|than)\s+DCLM\b', note='The supplied repository text gives corpus size but not the DCLM ratio.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
