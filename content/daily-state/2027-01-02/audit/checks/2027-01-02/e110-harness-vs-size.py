import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e110-harness-vs-size', 'artifact': 'episode', 'type': 'comparison', 'story': 'Ajax and Odysseus commentary', 'quote': 'from the harness and tool router rather than raw model size'}


def check(ctx):
    return ctx.need('pewdiepie2', ctx.find('pewdiepie2', r'\+13\.5 points from the Odysseus harness.*\+15\.0 from training'), 'The source compares harness and training stages, not separate router and model-size effects.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
