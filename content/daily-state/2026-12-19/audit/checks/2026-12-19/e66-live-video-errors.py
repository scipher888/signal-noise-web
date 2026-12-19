import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e66-live-video-errors', 'artifact': 'episode', 'type': 'qualifier', 'story': 'GPT-Live-1.2', 'quote': 'live video can miss quick movements, misread small text, or claim skipped steps finished'}


def check(ctx):
    return ctx.require('openai', r'While using live video, the model may make mistakes, such as missing quick movements, misreading small text, or claiming you completed a step you actually skipped')


if __name__ == '__main__':
    run_cli(CLAIM, check)
