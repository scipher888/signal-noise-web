import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e03-ten-coworkers', 'artifact': 'episode', 'type': 'number', 'story': 'Shared AI Agents', 'quote': 'answers ten different coworkers inside a shared Slack channel'}


def check(ctx):
    q = ctx.find('langchain', r'(?:answers|responds to) (?:ten|10) (?:different )?(?:coworkers|teammates|users) in (?:a )?shared Slack channel')
    if q: return ctx.ok('langchain', q)
    return ctx.need('langchain', ctx.find('langchain', r'accessible in Slack DMs, and in channels that enable multiplayer experiences'), 'The source gives no count of ten; check whether the artifact clearly presents this as hypothetical.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
