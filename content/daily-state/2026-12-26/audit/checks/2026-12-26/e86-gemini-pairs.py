import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e86-gemini-pairs', 'artifact': 'episode', 'type': 'comparison', 'story': 'Multi-agent drift', 'quote': 'Gemini four Argon and Carbon showed broader misalignment fantasies in forty-one and nineteen of ninety-nine paired chats'}


def check(ctx):
    return ctx.require('multi', r'Gemini 4 models \(Argon and Carbon\)', r'Neither model endorsed or relished a fantasy of misalignment', r'conversation with another instance of itself, however, Argon did so in 41/99 conversations and Carbon in 19/99')


if __name__ == '__main__':
    run_cli(CLAIM, check)
