import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e167-race-analogy', 'artifact': 'episode', 'type': 'comparison', 'story': 'OpenAI capability index', 'quote': 'asks observers to grade a race where only one runner sees the track'}


def check(ctx):
    return ctx.need('openai2', ctx.find('openai2', r'The gain rests on models outsiders cannot inspect'), 'Editorial analogy.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
