import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e08-demo-scope', 'artifact': 'episode', 'type': 'attribution', 'story': 'Voyager', 'quote': 'OpenAI showcased gains across chip design, GPU kernels, robotics, physical engineering, forecasting, games, and autonomous software'}


def check(ctx):
    return ctx.require('openai', r'latest results with GPT-Ada suggest.{0,150}chips from scratch', r'rewriting GPU kernels', r'GPT-Ada outperformed earlier OpenAI models both in the real world and in simulation', r'candidate model for Voyager identified a design that reduced CX-5 simulated drag', r'candidate model for Voyager reduced forecast error', r'used GPT-Ada to turn CRITTERZ Island into a playable game', r'step change in GPT-Ada.s ability to autonomously build complex software')


if __name__ == '__main__':
    run_cli(CLAIM, check)
