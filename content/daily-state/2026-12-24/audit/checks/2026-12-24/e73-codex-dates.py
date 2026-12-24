import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e73-codex-dates', 'artifact': 'episode', 'type': 'number', 'story': 'EIM-1 retrospective', 'quote': 'a December seventeenth to nineteenth Codex session'}


def check(ctx):
    return ctx.require('openai22', r'On December 17, an OpenAI employee configured Codex to use EIM-1', r'the session was paused at 1:20:53 a\.m\. PST on December 19')


if __name__ == '__main__':
    run_cli(CLAIM, check)
