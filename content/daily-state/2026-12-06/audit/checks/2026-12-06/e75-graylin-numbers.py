import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 'e75-graylin-numbers', 'artifact': 'episode', 'type': 'qualifier', 'story': 'AI geopolitics', 'quote': 'his traffic and lobbying numbers were unverified by the outlet'}


def check(ctx):
    return ctx.require('us', r'He cited Open Router traffic figures', r'Those figures were his account and have not been independently verified by Clash Report', r'There are four times as many lobbyists', r'Clash Report has not independently verified that figure')


if __name__ == '__main__':
    run_cli(CLAIM, check)
