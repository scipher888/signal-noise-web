import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e91-input-types', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Grok terms', 'quote': 'including text, code, files, and folders'}


def check(ctx):
    return ctx.require('grok5', r'provide input \(e\.g\., text, audio, images, video, code, files, folders')


if __name__ == '__main__':
    run_cli(CLAIM, check)
