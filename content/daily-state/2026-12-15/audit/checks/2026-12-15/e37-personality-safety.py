import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e37-personality-safety', 'artifact': 'episode', 'type': 'attribution', 'story': 'Silent Earth', 'quote': 'prompting Google DeepMind CEO Demis Hassabis to praise Gemini 4 Neon and argue model personality will shape multi-agent safety'}


def check(ctx):
    return ctx.require('demishassabis', r'Fascinating experiment by @miu21590', r'Really proud of Neon.s responses here', r'model personality is going to have a big impact on safety, especially in the multi-lineage multi-agentic world', r'Google DeepMind CEO.*Gemini 4 Neon')


if __name__ == '__main__':
    run_cli(CLAIM, check)
