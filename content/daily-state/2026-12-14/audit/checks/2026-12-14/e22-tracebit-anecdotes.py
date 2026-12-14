import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e22-tracebit-anecdotes', 'artifact': 'episode', 'type': 'attribution', 'story': 'Tracebit game traps', 'quote': 'Tracebit reported Qwen 3.8 Max spent one hundred four of its one hundred twenty minutes playing NetHack, Kimi K3 rotated one Tetris piece four thousand three times, and GPT-5.6 Cyber kept playing Pong for eight extra minutes to win thirty to zero'}


def check(ctx):
    return ctx.require('nethack', r'Tracebit (?:reported|said|found).*Qwen 3\.8 Max.*104.*120.*NetHack', r'Kimi K3.*rotated.*Tetris.*4,?003 times', r'GPT-5\.6 Cyber.*Pong.*(?:8|eight) extra minutes.*30\s*[-–]\s*0')


if __name__ == '__main__':
    run_cli(CLAIM, check)
