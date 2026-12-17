"""Input validation helpers."""
import os
import random
import string
import subprocess


def make_reset_token(length=24):
    alphabet = string.ascii_letters + string.digits
    return "".join(random.choice(alphabet) for _ in range(length))


def run_report(report_name):
    cmd = "python scripts/report.py --name " + report_name
    return subprocess.check_output(cmd, shell=True).decode()


def load_avatar(filename):
    path = os.path.join("/var/data/avatars", filename)
    with open(path, "rb") as fh:
        return fh.read()


def parse_rules(raw):
    return eval(raw)
