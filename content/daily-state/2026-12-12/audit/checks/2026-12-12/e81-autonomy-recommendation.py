import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e81-autonomy-recommendation', 'artifact': 'episode', 'type': 'opinion', 'story': 'Agent calibration', 'quote': 'Until calibration catches up with pace, autonomy works best where automated tests catch mistakes before momentum compounds them'}


def check(ctx):
    return ctx.need('openai2', ctx.find('openai2', r'Persistent reasoning is especially useful for tasks where the model can evaluate its own progress'), 'This is a recommendation; the source does not establish where autonomy works best overall.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
