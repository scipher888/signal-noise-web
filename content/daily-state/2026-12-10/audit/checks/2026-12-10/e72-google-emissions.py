import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e72-google-emissions', 'artifact': 'episode', 'type': 'number', 'story': 'Grid accounting', 'quote': 'clean-energy purchases, which cut emissions eighty-nine percent on Google-hosted sites when counted'}


def check(ctx):
    return ctx.require('openai', r'For Google sites, counting the renewable energy our providers buy lowers emissions by 89%', note='An accounting comparison, not a measured physical emissions reduction.')


if __name__ == '__main__':
    run_cli(CLAIM, check)
