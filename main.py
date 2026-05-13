import boto3
import app_args_parser
import config
import os
from cognito_migration.exporter import Exporter
import file


def exports(args, config):
    print("running export user accounts with:", args)

    client = boto3.client("cognito-idp")
    exporter = Exporter(client, config)
    users = exporter.list_all_accounts()
    users.sort(key=lambda x: x["email"].lower())

    print("export user accounts success:", users)

    print("writing user accounts into:", args.output)
    file.write_file(users, args.output)
    print("write user accounts success")
    pass


def main():
    args = app_args_parser.get_running_args()
    print("Script is running")
    cfg = config.Config()
    match args.method:
        case "exports":
            exports(args, cfg.get_exporter_config())
        case _:
            print("invalid method [exports]:", args.method)
            os._exit(1)
    print("Script terminated")


if __name__ == "__main__":
    main()
