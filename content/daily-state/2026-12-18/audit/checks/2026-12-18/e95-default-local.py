import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e95-default-local', 'artifact': 'episode', 'type': 'opinion', 'story': 'NemoChonks', 'quote': 'putting credible frontier coding and cyber defense inside a single Hopper GPU shifts open models from novelty toys to default local infrastructure'}


def check(ctx):
    return ctx.need('mistral', ctx.find('mistral', r'Nano delivers.*run on a single NVIDIA Hopper GPU'), 'The hardware claim does not establish a shift in default adoption.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
