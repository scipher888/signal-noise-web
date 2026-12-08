import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e17-ai-use-by-task', 'artifact': 'episode', 'type': 'comparison', 'story': 'MIT–Anthropic trial', 'quote': 'Treated researchers used AI more for data cleaning, statistical coding, and robustness checks'}


def check(ctx):
    return ctx.require('anthropic', r'Their AI use did increase.*data cleaning; analysis and coding; robustness checks', r'Compared with the control group, treated participants were.*data cleaning.*analysis.*robustness checks')


if __name__ == '__main__':
    run_cli(CLAIM, check)
