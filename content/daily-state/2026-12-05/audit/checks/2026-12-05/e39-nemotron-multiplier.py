import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e39-nemotron-multiplier', 'artifact': 'episode', 'type': 'comparison', 'story': 'Atlantic-CC', 'quote': 'one point three times more than Nemotron-CC'}


def check(ctx):
    return ctx.require('atlantic', r'(?:1\.3\s*[×x]|1\.3 times)\s+(?:as many |more )?(?:usable )?tokens\s+(?:as|than)\s+Nemotron-CC\b')


if __name__ == '__main__':
    run_cli(CLAIM, check)
