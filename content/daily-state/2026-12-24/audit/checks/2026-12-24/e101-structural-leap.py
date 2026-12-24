import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e101-structural-leap', 'artifact': 'episode', 'type': 'comparison', 'story': 'GPT-Ada showcase', 'quote': 'Having a model write physics code, mesh logic, and camera controls inside professional 3D tools is a genuine structural leap over pixel-by-pixel video generation'}


def check(ctx):
    return ctx.need('openai', ctx.find('openai', r'can write code and use professional 3D tools'), 'The workflow is documented, but the leap and characterization of the comparison class require human assessment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
