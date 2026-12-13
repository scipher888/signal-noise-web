import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e04-days-after', 'artifact': 'episode', 'type': 'comparison', 'story': 'TRACE Act', 'quote': 'just days after lawmakers proposed user registries for public model hubs'}


def check(ctx):
    return ctx.need('app0zai', ctx.find('app0zai', r'OpenAI \(Dec 12\)'), 'The Dec 9 bill announcement and Dec 12 proof drop are three days apart, but the date of the entire catalogue release needs confirmation.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
