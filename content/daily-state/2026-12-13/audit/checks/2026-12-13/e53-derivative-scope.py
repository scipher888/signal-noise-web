import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e53-derivative-scope', 'artifact': 'episode', 'type': 'qualifier', 'story': 'TRACE Act', 'quote': 'sweeping in fine-tunes, distillations, and quantizations of ecosystems like Qwen, DeepSeek, and Kimi'}


def check(ctx):
    q = ctx.find('impidev', r'The exact sweep awaits thresholds and designations, but ordinary Chinese models used for lawful work can qualify')
    if q:
        return ctx.fail('impidev', q, 'The derivative categories are named, but coverage of the cited ecosystems is conditional.')
    return ctx.need('impidev', None, 'Need the designation and threshold rules.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
