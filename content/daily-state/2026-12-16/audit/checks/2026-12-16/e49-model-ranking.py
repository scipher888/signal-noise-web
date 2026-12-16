import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e49-model-ranking', 'artifact': 'episode', 'type': 'comparison', 'story': 'Agent scaling', 'quote': 'Model 7 charting above Mythos 5.2'}


def check(ctx):
    q = ctx.find('kimmonismus', r'several unreleased internal models already score above Mythos 5\.2')
    return ctx.need('kimmonismus', q, 'The commentator identifies Model 7 in the next sentence; inspect the original chart to verify the plotted ranking.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
