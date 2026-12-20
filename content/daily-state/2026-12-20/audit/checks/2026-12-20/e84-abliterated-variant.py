import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e84-abliterated-variant', 'artifact': 'episode', 'type': 'qualifier', 'story': 'API costs and quotas', 'quote': 'an abliterated DeepSeek V4.1 Flash release'}


def check(ctx):
    return ctx.require('claude2', r'DeepSeek V4\.1 Flash uncensored \(abliterated\) API pricing', r'latest 1214 release')


if __name__ == '__main__':
    run_cli(CLAIM, check)
