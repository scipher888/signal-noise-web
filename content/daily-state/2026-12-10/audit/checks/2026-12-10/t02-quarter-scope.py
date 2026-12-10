import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't02-quarter-scope', 'artifact': 'takeaways', 'type': 'number', 'story': 'OpenAI resource use', 'quote': 'covering just over a quarter of its July 2026 inference capacity'}


def check(ctx):
    return ctx.need(None, None, 'drafted check rejected by the screen (imports, I/O or syntax); review by hand')


if __name__ == '__main__':
    run_cli(CLAIM, check)
