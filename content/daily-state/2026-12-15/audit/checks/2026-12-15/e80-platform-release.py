import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e80-platform-release', 'artifact': 'episode', 'type': 'attribution', 'story': 'DeepSeek Flash', 'quote': 'DeepSeek released open-weights DeepSeek V4.1 Flash 1214 across its app, API, Hugging Face, and OpenRouter'}


def check(ctx):
    q = ctx.find('deepseek', r'The new model is now live across Web, App & API')
    h = ctx.find('pawelhuryn', r'Open weights, already on Hugging Face')
    return ctx.need('deepseek', q, (h + ' ' if h else '') + 'The supplied scan mentions a marketplace listing but does not establish who published it there or when.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
