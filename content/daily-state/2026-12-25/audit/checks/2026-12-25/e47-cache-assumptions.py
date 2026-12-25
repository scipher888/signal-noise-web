import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e47-cache-assumptions', 'artifact': 'episode', 'type': 'qualifier', 'story': 'DeepMind medical preprint', 'quote': 'equalizing cache assumptions'}


def check(ctx):
    return ctx.require('gemini4', r'we also tested equalized agentic prefix-cache rates')


if __name__ == '__main__':
    run_cli(CLAIM, check)
