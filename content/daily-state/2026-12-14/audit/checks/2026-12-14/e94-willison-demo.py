import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e94-willison-demo', 'artifact': 'episode', 'type': 'attribution', 'story': 'Astra usage limits', 'quote': 'Developer Simon Willison demonstrated Astra writing a sixteen-hundred-line C++ animation engine and driving Blender'}


def check(ctx):
    return ctx.require('simonw', r'Astra.*1,?600.line C\+\+ animation engine', r'(?:Astra|it).*(?:drive|driving|drove|controlled) Blender')


if __name__ == '__main__':
    run_cli(CLAIM, check)
