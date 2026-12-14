import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e62-candor-opinion', 'artifact': 'episode', 'type': 'opinion', 'story': 'Amodei and Model 7', 'quote': 'publishing risk downgrades and the unredacted memory dispute is an unusually candid signal'}


def check(ctx):
    return ctx.need('thezvi', ctx.find('thezvi', r'The candor here is excellent'), 'Evaluative judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
