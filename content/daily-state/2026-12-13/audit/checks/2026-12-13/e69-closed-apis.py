import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e69-closed-apis', 'artifact': 'episode', 'type': 'attribution', 'story': 'TRACE Act', 'quote': 'critics argue registration rules would push developers toward closed APIs'}


def check(ctx):
    q = ctx.find('impidev', r'Additional friction around Qwen, DeepSeek, Kimi and their derivatives could make proprietary hosted services more attractive to some users')
    if q:
        return ctx.fail('impidev', q, 'Artem suggests a possibility for some users, not a certain shift by developers; the source does not establish plural critics.')
    return ctx.need('impidev', None, 'Need the attributed criticism.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
