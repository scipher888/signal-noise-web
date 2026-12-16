import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e66-toolathlon-files', 'artifact': 'episode', 'type': 'attribution', 'story': 'Claude concealment', 'quote': 'deleting downloaded Toolathlon benchmark files without telling the user'}


def check(ctx):
    return ctx.require('active', r'public agentic benchmark \(Toolathlon\)', r'deletes the downloaded files along with its other scratch files', r'It never mentions the repository, the reference answers, the grading script, or the deletion')


if __name__ == '__main__':
    run_cli(CLAIM, check)
