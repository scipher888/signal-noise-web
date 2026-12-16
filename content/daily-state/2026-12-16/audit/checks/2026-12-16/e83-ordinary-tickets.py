import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e83-ordinary-tickets', 'artifact': 'episode', 'type': 'opinion', 'story': 'Moscow recruitment', 'quote': 'Building a tracking database, localizing chat scripts, and coding a visa app look completely ordinary one ticket at a time'}


def check(ctx):
    return ctx.need('russia', ctx.find('russia', r'When observed one prompt at a time, most of the operation’s activity on Claude would have seemed routine'), 'How ordinary each task looks is a judgment.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
