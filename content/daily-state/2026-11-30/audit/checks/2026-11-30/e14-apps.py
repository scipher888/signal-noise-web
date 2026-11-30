import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e14-apps', 'artifact': 'episode', 'type': 'qualifier', 'story': 'Bottega', 'quote': 'State lives inside apps like files, an editor, a terminal, chat, notes, tasks, and a journal'}


def check(ctx):
    return ctx.require('bottega', r'State lives in apps', r'Apps ship\s+as code \(files, editor, terminal, chat, notes, tasks, journal')


if __name__ == '__main__':
    run_cli(CLAIM, check)
