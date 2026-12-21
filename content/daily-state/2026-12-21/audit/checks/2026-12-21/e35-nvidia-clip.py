import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e35-nvidia-clip', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeClaude backlash', 'quote': 'On Saturday night, an Nvidia account posted a March Lex Fridman clip of CEO Jensen Huang warning that keeping everything proprietary makes research and innovation hard, adding a caption that restricting research confuses them'}


def check(ctx):
    return ctx.require('anthropic', r'An Nvidia X account posted a video of CEO Jensen Huang on Saturday night with the caption: .Trying to restrict research confuses us', r'If everything is proprietary, it.s hard to do research and it.s hard to innovate on top of.*Huang said in the clip from a March interview with podcaster Lex Fridman')


if __name__ == '__main__':
    run_cli(CLAIM, check)
