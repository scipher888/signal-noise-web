import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'lib'))
from auditlib import *  # noqa

CLAIM = {'id': 't05-software-purpose', 'artifact': 'takeaways', 'type': 'attribution', 'story': 'Moscow recruitment network', 'quote': 'recruitment software funneling foreign job seekers toward Russian combat'}


def check(ctx):
    return ctx.require('russia', r'CRM\) system designed to track the recruitment pipeline from targets’ first interaction with advertisements through their arrival in Russia and enlistment in the Russian Armed Forces', r'The pipeline was intended to end with the recruit enlisted.*to serve in active combat', r'targeted economically vulnerable job seekers in low-income countries')


if __name__ == '__main__':
    run_cli(CLAIM, check)
