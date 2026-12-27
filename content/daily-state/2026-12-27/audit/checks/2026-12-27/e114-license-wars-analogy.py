import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e114-license-wars-analogy', 'artifact': 'episode', 'type': 'comparison', 'story': 'No Claude license', 'quote': 'baking named-company exclusions into permissive licenses repeats the source-available license wars of earlier software eras'}


def check(ctx):
    return ctx.need('ant', ctx.find('ant', r'Built on the permissive style of the MIT license'), 'No source on the historical licensing disputes or their comparability is supplied.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
