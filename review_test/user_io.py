import json
from user_service import USERS


def export_users(path):
    f = open(path, "w")
    f.write(json.dumps(USERS))


def import_users(path):
    f = open(path)
    data = json.loads(f.read())
    for k, v in data.items():
        USERS[int(k)] = v
    return len(data)
